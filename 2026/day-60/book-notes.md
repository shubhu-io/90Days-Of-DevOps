## Day 60 — Capstone: Deploy WordPress + MySQL on Kubernetes

**Task**

- Create a `capstone` namespace and make it the default context namespace.
- Deploy MySQL 8.0 as a StatefulSet with a Secret, a headless Service, resource limits and a `volumeClaimTemplates` claim.
- Deploy WordPress with 2 replicas, wired to MySQL through a ConfigMap + Secret, with probes and resources.
- Expose WordPress on NodePort `30080` and complete the setup wizard.
- Prove self-healing (pod deletion) and persistence (posts survive a MySQL restart), attach an HPA, and compare the hand-written stack with the Bitnami Helm chart.
- Delete the namespace, verify everything is gone, and reset the context.

![`kubectl get all -n capstone` (3 pods, the headless MySQL Service, the WordPress NodePort, `2/2` Deployment, StatefulSet, HPA) plus `kubectl get pvc`…](images/01-get-all.png)

*Figure 60.1 — `kubectl get all -n capstone` (3 pods, the headless MySQL Service, the WordPress NodePort, `2/2` Deployment, StatefulSet, HPA) plus `kubectl get pvc`…*

### Architecture

Every layer from the last ten days appears once, and each arrow is a real dependency:

The request path is browser → NodePort Service → one of two WordPress pods. WordPress then resolves `mysql-0.mysql.capstone.svc.cluster.local`, which the headless Service answers with the pod IP of `mysql-0`; MySQL reads and writes the 1Gi claim. The HPA watches the WordPress pods' CPU against the requests set on the Deployment.

### Solution

#### Task 1: Create the Namespace (Day 52)

Setting the default namespace is a convenience only; the manifests below still declare `namespace: capstone` so they are unambiguous in Git and applying them can never hit the wrong namespace.

#### Task 2: Deploy MySQL (Days 54-56)

MySQL is the stateful tier: it needs a stable pod name, a stable DNS record and a volume that follows the pod across restarts. That combination is exactly StatefulSet + headless Service + `volumeClaimTemplates`.

`mysql-secret.yaml` — `stringData` takes plain text and encodes it on the way in (`data` would need base64 by hand):

The `mysql:8.0` entrypoint reads these four variables on first start: create the database named by `MYSQL_DATABASE`, create `MYSQL_USER`, grant it access, and set the root password. `envFrom` passes all of them at once instead of four `valueFrom` blocks.

`mysql-service.yaml` — `clusterIP: None` makes it headless, so DNS returns the pod IP instead of a virtual IP:

![`kubectl exec` into `mysql-0`, `SHOW DATABASES;` with `wordpress` present, and `SELECT COUNT(*)` from `information_schema.tables` returning `12`.](images/02-mysql-showdb.png)

*Figure 60.2 — `kubectl exec` into `mysql-0`, `SHOW DATABASES;` with `wordpress` present, and `SELECT COUNT(*)` from `information_schema.tables` returning `12`.*

`mysql-statefulset.yaml` — `serviceName: mysql` is what wires the pod to that headless Service and creates the per-pod DNS name:

Apply and watch the two things that gate the rest of the lab — pod readiness and the claim binding:

A `Pending` claim means no StorageClass answered — `kubectl get storageclass` must show one marked `(default)`.

Now verify the schema really exists, which also proves the Secret was consumed correctly:

`wordpress` is present because `MYSQL_DATABASE` said so. The 12 tables were not created by the Secret — WordPress itself created them when the first pod connected, which also proves the network path from WordPress to MySQL works.

#### Task 3: Deploy WordPress (Days 52, 54, 57)

WordPress is stateless: uploads and posts live in MySQL, so the two replicas are interchangeable and a Deployment is the right controller. Non-sensitive config goes in a ConfigMap, credentials come from the Secret with `secretKeyRef`.

![the wizard at `http://minikube:30080/wp-admin/install.php` with site title `DevOps Capstone` and user `admin` filled in.](images/03-wordpress-site.png)

*Figure 60.3 — the wizard at `http://minikube:30080/wp-admin/install.php` with site title `DevOps Capstone` and user `admin` filled in.*

`wordpress-configmap.yaml` — the host uses the per-pod DNS pattern `<pod>.<service>.<namespace>.svc.cluster.local`:

`wordpress-deployment.yaml` — `envFrom` for the ConfigMap, `secretKeyRef` for the two credentials, plus the Day 57 resources and probes:

Why `/wp-login.php` and not `/`: before the wizard runs, `/` redirects to `/wp-admin/install.php`, and a redirect can fail an `httpGet` probe depending on configuration. `/wp-login.php` answers on a healthy install either way, so it is a stable readiness signal. `initialDelaySeconds: 30/60` buys PHP time to boot and to reach MySQL on a slow node — without it the kubelet restarts the container before it ever serves a request.

#### Task 4: Expose WordPress (Day 53)

`wordpress-service.yaml` — a NodePort in the allowed `30000-32767` range so the URL is predictable:

Reach it:

With minikube the URL looks like `http://192.168.49.2:30080/wp-admin/install.php`; the browser capture used the `minikube` host alias on the same port. Complete the wizard — site title `DevOps Capstone`, username `admin`, a password of 12+ characters — then publish a test post, e.g. `capstone-persistence-test`.

Two things to know: both replicas share one database, so the wizard only runs once (the second pod serves the same site), and the admin password lives in MySQL, not in the manifest.

![`kubectl get pods -w` replacing a terminated WordPress pod (`Pending` → `ContainerCreating` → `Running` in 6 s), the deletion of `mysql-0`, its…](images/04-self-healing.png)

*Figure 60.4 — `kubectl get pods -w` replacing a terminated WordPress pod (`Pending` → `ContainerCreating` → `Running` in 6 s), the deletion of `mysql-0`, its…*

#### Task 5: Test Self-Healing and Persistence

Kubernetes controllers reconcile: delete a pod and the owning controller creates a replacement. What changes between the two tiers is the storage guarantee.

That is controller-driven pod replacement, not a restart: the Deployment terminated one replica and had a substitute `Running` in 6 seconds, with no Service downtime because the other replica kept serving.

Now the stateful tier:

Note the name: the replacement is still `mysql-0` (StatefulSet identity), and it came back attached to the same claim. Confirm the posts survived by querying the database directly instead of trusting the UI cache:

Four rows after the pod was destroyed: the PVC — not the container — is the source of truth. WordPress may briefly show `Error establishing a database connection` while `mysql-0` replays InnoDB recovery; wait 30-60 s and refresh.

The limit of that guarantee is scope: PVCs are namespaced, so `kubectl delete namespace capstone` in Task 8 removes the data too.

#### Task 6: Set Up HPA (Day 58)

`wordpress-hpa.yaml` — `minReplicas: 2` matches the Deployment so the HPA does not scale in on creation:

![`kubectl get hpa` at `12%/50%` with `MINPODS 2 / MAXPODS 10`, `describe hpa` conditions (`AbleToScale`, `ScalingActive`), and the container resources…](images/05-hpa.png)

*Figure 60.5 — `kubectl get hpa` at `12%/50%` with `MINPODS 2 / MAXPODS 10`, `describe hpa` conditions (`AbleToScale`, `ScalingActive`), and the container resources…*

`12%` is `12m` of CPU against the `100m` request on the WordPress container — which is exactly why the request matters:

The full stack, in one view — and note what `kubectl get all` does *not* include:

`get all` skips PVCs, Secrets, ConfigMaps and Endpoints — the PVC line needs its own command, and the `5Gi` in the capture below is the capacity from that run's claim (the manifest in this folder asks for `1Gi`).

#### Task 7: (Bonus) Compare with Helm (Day 59)

Same application, one command:

Count the objects each approach produced:

Nine versus twenty-one. The chart's extra objects are not filler: it adds a MariaDB StatefulSet plus its Service, a ServiceAccount, readiness/liveness probes on both tiers, a PodDisruptionBudget, and metrics-ready annotations. Bitnami ships MariaDB rather than MySQL — compatible with WordPress, but not the same server, which matters if you need MySQL-specific features or an exact version match.

Which gives more control? The hand-written YAML: every probe path, the exact `volumeClaimTemplates` size, the exact DNS name. Which is faster and more production-ready? The chart, because it also encodes the parts you would forget under deadline. Production usually starts from the chart and overrides values.

#### Task 8: Clean Up and Reflect

Deleting the namespace garbage-collects every namespaced object in it — pods, Services, Deployment, StatefulSet, HPA, Secret, ConfigMap and the PVC. Confirm it is gone before moving on:

![`9` objects for the hand-written stack versus `21` for `bitnami/wordpress` `23.1.21` (app `6.6.2`), with the chart's MariaDB and WordPress pods…](images/06-helm-compare.png)

*Figure 60.6 — `9` objects for the hand-written stack versus `21` for `bitnami/wordpress` `23.1.21` (app `6.6.2`), with the chart's MariaDB and WordPress pods…*

The namespace disappears immediately; its PVs may linger briefly while the provisioner deletes the backing directories, then they disappear too.

### Verification

- `kubectl get pods -n capstone` showed `mysql-0` and two `wordpress-*` pods, all `1/1 Running`; `kubectl get pvc` showed `mysql-data-mysql-0` `Bound`. ✅
- `SHOW DATABASES;` inside `mysql-0` listed the `wordpress` database, and `information_schema.tables` reported **12** tables created by WordPress. ✅
- The wizard loaded at `http://minikube:30080/wp-admin/install.php`; the site was installed with title `DevOps Capstone` and the test post was published. ✅
- Deleting the WordPress pod produced a replacement `Running` in 6 s; deleting `mysql-0` recreated it with the same name and the same claim. ✅
- `SELECT COUNT(*) FROM wordpress.wp_posts;` returned **4** after both deletions — persistence proven at the data layer, not just in the browser. ✅
- `kubectl get hpa -n capstone` showed min **2**, max **10**, target `50%`, and `TARGETS 12%/50%` (not `<unknown>`), with `ScalingActive True` / `ValidMetricFound`. ✅
- Helm created **21** objects for the same app where the hand-written stack created **9**; both ran the same WordPress version (`6.6.2`). ✅
- `kubectl delete namespace capstone` removed every namespaced object, and the context was reset to `default`. ✅

### Key Learnings

- The split follows state: MySQL is a StatefulSet (stable name, stable DNS, stable volume), WordPress is a Deployment (interchangeable replicas behind one Service).
- A headless Service (`clusterIP: None`) is what turns a Service into a DNS record per pod; that is how `mysql-0.mysql.capstone.svc.cluster.local` resolves to one specific pod.
- `serviceName` on the StatefulSet and the Service name must match, or the per-pod DNS name never appears.
- `volumeClaimTemplates` creates one PVC per replica (`mysql-data-mysql-0`), and the pod always rebinds to it — the reason the replacement pod keeps its data and its name.
- `envFrom` injects a whole Secret/ConfigMap; `secretKeyRef` injects one key. ConfigMap for `WORDPRESS_DB_HOST`/`WORDPRESS_DB_NAME`, Secret for user/password, is the standard split.
- Probes on `/wp-login.php` with 30-60 s initial delays are survivable; probes on `/` before installation are not, because the 302 redirect can fail the check.
- Requests are the denominator of HPA math: `12m / 100m = 12%`. A limit alone (`500m`) would make that calculation impossible.
- `kubectl get all` is a convenience filter, not the full inventory — PVCs, Secrets, ConfigMaps, Endpoints and PDBs need their own commands.
- Self-healing is per controller: Deployment replaces pods for availability, StatefulSet replaces them for identity, and neither replaces the volume.
- Deleting a namespace deletes PVCs and therefore data; deleting a pod does not. That is the whole persistence lesson in two commands.
- Nine hand-written objects versus twenty-one chart objects for the same app: Helm's value is not fewer YAML files, it is the extra production guards you did not have to remember.
| Concept | Learned |
|---|---|
| Namespace | Day 52 |
| Deployment + rollouts | Day 52 |
| Services (ClusterIP/NodePort) | Day 53 |
| ConfigMap + Secret | Day 54 |
| Persistent Volumes + PVC | Day 55 |
| StatefulSet + headless Service | Day 56 |
| Resources + probes | Day 57 |
| Metrics Server + HPA | Day 58 |
| Helm charts | Day 59 |

### Reflection

- **What was hardest:** the ordering, not the YAML. MySQL must be Ready and the schema initialized before WordPress starts, and nothing in Kubernetes enforces that for you — `rollout status` plus a real `SHOW DATABASES` check is the manual substitute for a dependency graph.
- **What clicked:** the state split. Once "StatefulSet for data, Deployment for the app" is the rule, every other choice (headless Service, PVC, probe paths) follows from it instead of being memorized.
- **What I would add for production:** a real `storageClassName` with backups (Velero) instead of hostpath; Sealed Secrets or External Secrets instead of a committed Secret; Ingress + TLS instead of NodePort; a `PodDisruptionBudget` and `topologySpreadConstraints` for the app tier; and the WordPress uploads directory on shared storage (EFS/NFS) so both replicas see the same media files — currently uploads land on one pod's local disk and are lost when it is replaced.

### Troubleshooting / Gotchas

- PVC stuck `Pending`: no default StorageClass — `kubectl get storageclass` must show `(default)`; add the `storageClassName` explicitly if it does not.
- `mysql-0` in `CrashLoopBackOff` with `Permission denied` on `/var/lib/mysql`: a stale claim from an earlier run owns the directory with different UIDs — `kubectl delete pvc -n capstone --all` and re-apply from clean.
- `Error establishing a database connection` in the browser: WordPress came up before MySQL, or `WORDPRESS_DB_HOST` does not match the headless DNS name — verify with `kubectl exec mysql-0 -n capstone -- hostname -f`, then restart the WordPress pods.
- `wordpress` pods restarting every minute: probe path or delay too aggressive for the node — check `kubectl describe pod` for `Liveness probe failed` and raise `initialDelaySeconds` to 90.
- `nodePort: 30080` rejected as already allocated: a leftover Service from an earlier run (possibly in another namespace) holds it — `kubectl get svc -A | Select-String 30080`, or pick another port in range.
- Wizard shows "Error establishing a database connection" only on the second replica: the replicas share MySQL, so if one pod can connect and the other cannot, the failing pod is on a node with a stale connection — restart it; both must resolve `mysql-0.mysql...`.
- HPA shows `<unknown>/50%`: Metrics Server not Ready (Day 58 regression) or the container has no `requests.cpu` — confirm `kubectl top pods -n capstone` returns numbers first.
- Uploaded media disappears after a pod is replaced: expected with two replicas and no shared volume — WordPress stores uploads on the pod filesystem; production needs RWX storage or object storage.
- `helm install` for the comparison fails on an existing release name: a previous `helm-demo` release is still recorded — `helm list -A` then `helm uninstall helm-demo -n helm-demo`.
- `kubectl delete namespace capstone` hangs in `Terminating`: a finalizer is stuck, usually a PVC whose provisioner is gone — inspect with `kubectl get namespace capstone -o json` and clear the finalizer only after confirming the PVs are disposable.

**Code for this day:** [`mysql-secret.yaml`](code/mysql-secret.yaml), [`mysql-service.yaml`](code/mysql-service.yaml), [`mysql-statefulset.yaml`](code/mysql-statefulset.yaml), [`wordpress-configmap.yaml`](code/wordpress-configmap.yaml), [`wordpress-deployment.yaml`](code/wordpress-deployment.yaml), [`wordpress-hpa.yaml`](code/wordpress-hpa.yaml), [`wordpress-service.yaml`](code/wordpress-service.yaml)


---


<a id="day-61-introduction-to-terraform-and-your-first-aws-infrastructure"></a>
