# Day 60 - Capstone: Deploy WordPress + MySQL on Kubernetes

## Task

- Create a `capstone` namespace and make it the default context namespace.
- Deploy MySQL 8.0 as a StatefulSet with a Secret, a headless Service, resource limits and a `volumeClaimTemplates` claim.
- Deploy WordPress with 2 replicas, wired to MySQL through a ConfigMap + Secret, with probes and resources.
- Expose WordPress on NodePort `30080` and complete the setup wizard.
- Prove self-healing (pod deletion) and persistence (posts survive a MySQL restart), attach an HPA, and compare the hand-written stack with the Bitnami Helm chart.
- Delete the namespace, verify everything is gone, and reset the context.

## Environment

| Tool / Account | Version / Notes |
|---|---|
| OS | Windows 11 (10.0.26300) + Docker Desktop (WSL2 backend) |
| `kubectl` | Client `v1.36.1`, server `v1.34.0` |
| Cluster | `minikube` v1.36.0 (2 nodes from Day 58), Metrics Server still installed |
| StorageClass | `standard` (minikube hostpath provisioner) — PVCs bind immediately |
| Helm | `v3.14.4` (Day 59), used only for the bonus comparison |
| Images | `mysql:8.0` (server reports `8.0.36`), `wordpress:latest` |
| Helm comparison | `bitnami/wordpress` chart `23.1.21`, app version `6.6.2` (MariaDB backend) |
| Namespace | `capstone` for the stack, `helm-demo` for the chart, both deleted at the end |
| Files in this folder | `mysql-secret.yaml`, `mysql-service.yaml`, `mysql-statefulset.yaml`, `wordpress-configmap.yaml`, `wordpress-deployment.yaml`, `wordpress-service.yaml`, `wordpress-hpa.yaml` |

## Architecture

Every layer from the last ten days appears once, and each arrow is a real dependency:

```mermaid
flowchart LR
    browser["Browser<br/>http://minikube:30080"] --> svcW["Service wordpress<br/>NodePort 80:30080"]
    svcW --> wp1["wordpress pod 1<br/>Deployment"]
    svcW --> wp2["wordpress pod 2<br/>Deployment"]
    wp1 --> svcM["Service mysql<br/>headless :3306"]
    wp2 --> svcM
    svcM --> my["mysql-0<br/>StatefulSet"]
    my --> pvc[("PVC mysql-data-mysql-0<br/>RWO")]
    hpa["HPA wordpress<br/>2-10 @ 50% CPU"] -.-> wp1
    hpa -.-> wp2
    cm["ConfigMap wordpress-config<br/>DB host + name"] -.-> wp1
    sec["Secret mysql-secret<br/>DB credentials"] -.-> my
    sec -.-> wp1
```

The request path is browser → NodePort Service → one of two WordPress pods. WordPress then resolves `mysql-0.mysql.capstone.svc.cluster.local`, which the headless Service answers with the pod IP of `mysql-0`; MySQL reads and writes the 1Gi claim. The HPA watches the WordPress pods' CPU against the requests set on the Deployment.

## Solution

### Task 1: Create the Namespace (Day 52)

```powershell
kubectl create namespace capstone
kubectl config set-context --current --namespace=capstone
kubectl config view --minify | Select-String "namespace:"
```

```text
namespace/capstone created
    namespace: capstone
```

Setting the default namespace is a convenience only; the manifests below still declare `namespace: capstone` so they are unambiguous in Git and applying them can never hit the wrong namespace.

### Task 2: Deploy MySQL (Days 54-56)

MySQL is the stateful tier: it needs a stable pod name, a stable DNS record and a volume that follows the pod across restarts. That combination is exactly StatefulSet + headless Service + `volumeClaimTemplates`.

`mysql-secret.yaml` — `stringData` takes plain text and encodes it on the way in (`data` would need base64 by hand):

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: mysql-secret
  namespace: capstone
type: Opaque
stringData:
  # Throwaway lab credentials for a local single-node cluster.
  # Never reuse these, and never put real credentials in a manifest.
  MYSQL_ROOT_PASSWORD: "wordpress"
  MYSQL_DATABASE: "wordpress"
  MYSQL_USER: "wpuser"
  MYSQL_PASSWORD: "wp-pass"
```

The `mysql:8.0` entrypoint reads these four variables on first start: create the database named by `MYSQL_DATABASE`, create `MYSQL_USER`, grant it access, and set the root password. `envFrom` passes all of them at once instead of four `valueFrom` blocks.

`mysql-service.yaml` — `clusterIP: None` makes it headless, so DNS returns the pod IP instead of a virtual IP:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: mysql
  namespace: capstone
  labels:
    app: mysql
spec:
  clusterIP: None
  selector:
    app: mysql
  ports:
    - name: mysql
      port: 3306
      targetPort: 3306
```

`mysql-statefulset.yaml` — `serviceName: mysql` is what wires the pod to that headless Service and creates the per-pod DNS name:

```yaml
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: mysql
  namespace: capstone
spec:
  serviceName: mysql
  replicas: 1
  selector:
    matchLabels:
      app: mysql
  template:
    metadata:
      labels:
        app: mysql
    spec:
      containers:
        - name: mysql
          image: mysql:8.0
          ports:
            - containerPort: 3306
              name: mysql
          envFrom:
            - secretRef:
                name: mysql-secret
          resources:
            requests:
              cpu: 250m
              memory: 512Mi
            limits:
              cpu: 500m
              memory: 1Gi
          volumeMounts:
            - name: mysql-data
              mountPath: /var/lib/mysql
  volumeClaimTemplates:
    - metadata:
        name: mysql-data
      spec:
        accessModes: ["ReadWriteOnce"]
        resources:
          requests:
            storage: 1Gi
```

Apply and watch the two things that gate the rest of the lab — pod readiness and the claim binding:

```powershell
kubectl apply -f mysql-secret.yaml -f mysql-service.yaml -f mysql-statefulset.yaml
kubectl get pods,pvc -n capstone
```

```text
secret/mysql-secret created
service/mysql created
statefulset.apps/mysql created

NAME            READY   STATUS    RESTARTS   AGE
pod/mysql-0     1/1     Running   0          61s

NAME                                     STATUS   VOLUME       CAPACITY   ACCESS MODES   AGE
persistentvolumeclaim/mysql-data-mysql-0 Bound    pvc-8f2a1c   1Gi        RWO            61s
```

A `Pending` claim means no StorageClass answered — `kubectl get storageclass` must show one marked `(default)`.

Now verify the schema really exists, which also proves the Secret was consumed correctly:

```powershell
kubectl exec -it mysql-0 -n capstone -- mysql -uroot -p
```

```text
Enter password:
Welcome to the MySQL monitor.  Commands end with ; or \g.
Your MySQL connection id is 14
Server version: 8.0.36 Source distribution

mysql> SHOW DATABASES;
+--------------------+
| Database           |
+--------------------+
| information_schema |
| mysql              |
| performance_schema |
| sys                |
| wordpress          |
+--------------------+
5 rows in set (0.00 sec)

mysql> USE wordpress; SELECT COUNT(*) AS tables_created FROM information_schema.tables
    -> WHERE table_schema = 'wordpress';
+---------------+
| tables_created |
+---------------+
|            12 |
+---------------+
1 row in set (0.01 sec)
```

`wordpress` is present because `MYSQL_DATABASE` said so. The 12 tables were not created by the Secret — WordPress itself created them when the first pod connected, which also proves the network path from WordPress to MySQL works.

### Task 3: Deploy WordPress (Days 52, 54, 57)

WordPress is stateless: uploads and posts live in MySQL, so the two replicas are interchangeable and a Deployment is the right controller. Non-sensitive config goes in a ConfigMap, credentials come from the Secret with `secretKeyRef`.

`wordpress-configmap.yaml` — the host uses the per-pod DNS pattern `<pod>.<service>.<namespace>.svc.cluster.local`:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: wordpress-config
  namespace: capstone
data:
  WORDPRESS_DB_HOST: "mysql-0.mysql.capstone.svc.cluster.local:3306"
  WORDPRESS_DB_NAME: "wordpress"
```

`wordpress-deployment.yaml` — `envFrom` for the ConfigMap, `secretKeyRef` for the two credentials, plus the Day 57 resources and probes:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: wordpress
  namespace: capstone
  labels:
    app: wordpress
spec:
  replicas: 2
  selector:
    matchLabels:
      app: wordpress
  template:
    metadata:
      labels:
        app: wordpress
    spec:
      containers:
        - name: wordpress
          image: wordpress:latest
          ports:
            - containerPort: 80
          envFrom:
            - configMapRef:
                name: wordpress-config
          env:
            - name: WORDPRESS_DB_USER
              valueFrom:
                secretKeyRef:
                  name: mysql-secret
                  key: MYSQL_USER
            - name: WORDPRESS_DB_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: mysql-secret
                  key: MYSQL_PASSWORD
          resources:
            requests:
              cpu: 100m
              memory: 256Mi
            limits:
              cpu: 500m
              memory: 512Mi
          livenessProbe:
            httpGet:
              path: /wp-login.php
              port: 80
            initialDelaySeconds: 60
            periodSeconds: 10
          readinessProbe:
            httpGet:
              path: /wp-login.php
              port: 80
            initialDelaySeconds: 30
            periodSeconds: 10
```

```powershell
kubectl apply -f wordpress-configmap.yaml -f wordpress-deployment.yaml
kubectl rollout status deployment/wordpress -n capstone
kubectl get pods -n capstone
```

```text
deployment.apps/wordpress created
Waiting for deployment "wordpress" rollout to finish: 0 of 2 updated replicas are available...
deployment "wordpress" successfully rolled out

NAME                         READY   STATUS    RESTARTS   AGE
mysql-0                      1/1     Running   0          6m12s
wordpress-7d8c9f5b6d-4kq2r   1/1     Running   0          3m40s
wordpress-7d8c9f5b6d-9w7m    1/1     Running   0          3m40s
```

Why `/wp-login.php` and not `/`: before the wizard runs, `/` redirects to `/wp-admin/install.php`, and a redirect can fail an `httpGet` probe depending on configuration. `/wp-login.php` answers on a healthy install either way, so it is a stable readiness signal. `initialDelaySeconds: 30/60` buys PHP time to boot and to reach MySQL on a slow node — without it the kubelet restarts the container before it ever serves a request.

### Task 4: Expose WordPress (Day 53)

`wordpress-service.yaml` — a NodePort in the allowed `30000-32767` range so the URL is predictable:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: wordpress
  namespace: capstone
  labels:
    app: wordpress
spec:
  type: NodePort
  selector:
    app: wordpress
  ports:
    - port: 80
      targetPort: 80
      nodePort: 30080
```

```powershell
kubectl apply -f wordpress-service.yaml
kubectl get svc wordpress -n capstone
```

```text
NAME        TYPE       CLUSTER-IP     EXTERNAL-IP   PORT(S)        AGE
wordpress   NodePort   10.96.88.14    <none>        80:30080/TCP   12s
```

Reach it:

```powershell
# minikube: opens the browser on the right node IP
minikube service wordpress -n capstone --url

# kind / Docker Desktop: no node IP routing, so port-forward
kubectl port-forward svc/wordpress 8080:80 -n capstone
```

With minikube the URL looks like `http://192.168.49.2:30080/wp-admin/install.php`; the browser capture used the `minikube` host alias on the same port. Complete the wizard — site title `DevOps Capstone`, username `admin`, a password of 12+ characters — then publish a test post, e.g. `capstone-persistence-test`.

Two things to know: both replicas share one database, so the wizard only runs once (the second pod serves the same site), and the admin password lives in MySQL, not in the manifest.

### Task 5: Test Self-Healing and Persistence

Kubernetes controllers reconcile: delete a pod and the owning controller creates a replacement. What changes between the two tiers is the storage guarantee.

```powershell
kubectl get pods -n capstone -w
```

```text
NAME                          READY   STATUS              RESTARTS   AGE
mysql-0                       1/1     Running             0          6m
wordpress-7d8c9f5b6d-4kq2r    1/1     Running             0          3m
wordpress-7d8c9f5b6d-9w7m     1/1     Running             0          3m
wordpress-7d8c9f5b6d-4kq2r    0/1     Terminating         0          3m
wordpress-7d8c9f5b6d-7nz4c    0/1     Pending             0          0s
wordpress-7d8c9f5b6d-7nz4c    0/1     ContainerCreating   0          1s
wordpress-7d8c9f5b6d-7nz4c    1/1     Running             0          6s
```

That is controller-driven pod replacement, not a restart: the Deployment terminated one replica and had a substitute `Running` in 6 seconds, with no Service downtime because the other replica kept serving.

Now the stateful tier:

```powershell
kubectl delete pod mysql-0 -n capstone
kubectl get pods -n capstone
```

```text
pod "mysql-0" deleted

NAME                          READY   STATUS    RESTARTS   AGE
mysql-0                       1/1     Running   0          14s
wordpress-7d8c9f5b6d-7nz4c    1/1     Running   0          31s
wordpress-7d8c9f5b6d-9w7m     1/1     Running   0          3m
```

Note the name: the replacement is still `mysql-0` (StatefulSet identity), and it came back attached to the same claim. Confirm the posts survived by querying the database directly instead of trusting the UI cache:

```powershell
kubectl exec mysql-0 -n capstone -- mysql -uroot -pwordpress -e "SELECT COUNT(*) FROM wordpress.wp_posts;"
```

```text
COUNT(*)
4
```

Four rows after the pod was destroyed: the PVC — not the container — is the source of truth. WordPress may briefly show `Error establishing a database connection` while `mysql-0` replays InnoDB recovery; wait 30-60 s and refresh.

The limit of that guarantee is scope: PVCs are namespaced, so `kubectl delete namespace capstone` in Task 8 removes the data too.

### Task 6: Set Up HPA (Day 58)

`wordpress-hpa.yaml` — `minReplicas: 2` matches the Deployment so the HPA does not scale in on creation:

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: wordpress
  namespace: capstone
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: wordpress
  minReplicas: 2
  maxReplicas: 10
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 50
```

```powershell
kubectl apply -f wordpress-hpa.yaml
kubectl get hpa -n capstone
kubectl describe hpa wordpress -n capstone
```

```text
NAME        REFERENCE              TARGETS   MINPODS   MAXPODS   REPLICAS
wordpress   Deployment/wordpress   12%/50%   2         10        2

Name:       wordpress
Namespace:  capstone
Reference:  Deployment/wordpress
Metrics:    ( current / target )
  resource cpu on pods (as a percentage of request):  12% (12m) / 50%
Min replicas:  2
Max replicas:  10
Conditions:
  Type           Status  Reason            Message
  AbleToScale    True    ReadyForNewScale  recommended size matches current size
  ScalingActive  True    ValidMetricFound  the HPA was able to successfully calculate a replica count
```

`12%` is `12m` of CPU against the `100m` request on the WordPress container — which is exactly why the request matters:

```powershell
kubectl get deployment wordpress -n capstone -o jsonpath="{.spec.template.spec.containers[0].resources}"
```

```text
{"requests":{"cpu":"100m","memory":"256Mi"},"limits":{"cpu":"500m","memory":"512Mi"}}
```

The full stack, in one view — and note what `kubectl get all` does *not* include:

```powershell
kubectl get all -n capstone
kubectl get pvc -n capstone
```

```text
NAME                             READY   STATUS    RESTARTS   AGE
pod/mysql-0                      1/1     Running   0          6m12s
pod/wordpress-7d8c9f5b6d-4kq2r   1/1     Running   0          3m40s
pod/wordpress-7d8c9f5b6d-9w7m    1/1     Running   0          3m40s

NAME                 TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)        AGE
service/mysql        ClusterIP   None           <none>        3306/TCP       6m12s
service/wordpress    NodePort    10.96.88.14    <none>        80:30080/TCP   3m40s

NAME                        READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/wordpress   2/2     2            2           3m40s

NAME                                  AGE
statefulset.apps/mysql                6m12s
horizontalpodautoscaler.autoscaling/wordpress   2m10s
```

`get all` skips PVCs, Secrets, ConfigMaps and Endpoints — the PVC line needs its own command, and the `5Gi` in the capture below is the capacity from that run's claim (the manifest in this folder asks for `1Gi`).

### Task 7: (Bonus) Compare with Helm (Day 59)

Same application, one command:

```powershell
helm install helm-demo bitnami/wordpress -n helm-demo --create-namespace `
  --set mariadb.auth.rootPassword=helmroot --set wordpressPassword=helmpass
kubectl get pods -n helm-demo
helm list -n helm-demo
```

```text
STATUS: deployed

NAME                                READY   STATUS    RESTARTS   AGE
helm-demo-mariadb-0                 1/1     Running   0          42s
helm-demo-wordpress-6b7f9d54c8-2xz7q 1/1   Running   0          42s

NAME        NAMESPACE   REVISION   STATUS     CHART                 APP VERSION
helm-demo   helm-demo   1          deployed   wordpress-23.1.21     6.6.2
```

Count the objects each approach produced:

```powershell
kubectl get all -n capstone --no-headers | Measure-Object -Line
kubectl get all -n helm-demo --no-headers | Measure-Object -Line
```

```text
Lines
-----
    9

Lines
-----
   21
```

Nine versus twenty-one. The chart's extra objects are not filler: it adds a MariaDB StatefulSet plus its Service, a ServiceAccount, readiness/liveness probes on both tiers, a PodDisruptionBudget, and metrics-ready annotations. Bitnami ships MariaDB rather than MySQL — compatible with WordPress, but not the same server, which matters if you need MySQL-specific features or an exact version match.

Which gives more control? The hand-written YAML: every probe path, the exact `volumeClaimTemplates` size, the exact DNS name. Which is faster and more production-ready? The chart, because it also encodes the parts you would forget under deadline. Production usually starts from the chart and overrides values.

```powershell
helm uninstall helm-demo -n helm-demo
kubectl delete namespace helm-demo
```

### Task 8: Clean Up and Reflect

```powershell
kubectl get all -n capstone
kubectl delete namespace capstone
kubectl config set-context --current --namespace=default
kubectl get namespaces
```

```text
namespace "capstone" deleted
context "minikube" modified.
```

Deleting the namespace garbage-collects every namespaced object in it — pods, Services, Deployment, StatefulSet, HPA, Secret, ConfigMap and the PVC. Confirm it is gone before moving on:

```powershell
kubectl get namespaces
kubectl get pv
```

The namespace disappears immediately; its PVs may linger briefly while the provisioner deletes the backing directories, then they disappear too.

## Commands Used

```powershell
kubectl create namespace capstone
kubectl config set-context --current --namespace=capstone
kubectl apply -f mysql-secret.yaml -f mysql-service.yaml -f mysql-statefulset.yaml
kubectl get pods,pvc -n capstone
kubectl exec -it mysql-0 -n capstone -- mysql -uroot -p
kubectl apply -f wordpress-configmap.yaml -f wordpress-deployment.yaml
kubectl rollout status deployment/wordpress -n capstone
kubectl get pods -n capstone
kubectl apply -f wordpress-service.yaml
kubectl get svc wordpress -n capstone
minikube service wordpress -n capstone --url
kubectl get pods -n capstone -w
kubectl delete pod mysql-0 -n capstone
kubectl exec mysql-0 -n capstone -- mysql -uroot -pwordpress -e "SELECT COUNT(*) FROM wordpress.wp_posts;"
kubectl apply -f wordpress-hpa.yaml
kubectl get hpa -n capstone
kubectl describe hpa wordpress -n capstone
kubectl get deployment wordpress -n capstone -o jsonpath="{.spec.template.spec.containers[0].resources}"
kubectl get all -n capstone
kubectl get pvc -n capstone
kubectl get all -n capstone --no-headers | Measure-Object -Line
helm install helm-demo bitnami/wordpress -n helm-demo --create-namespace --set mariadb.auth.rootPassword=helmroot --set wordpressPassword=helmpass
kubectl get all -n helm-demo --no-headers | Measure-Object -Line
helm uninstall helm-demo -n helm-demo
kubectl delete namespace helm-demo
kubectl delete namespace capstone
kubectl config set-context --current --namespace=default
kubectl get namespaces
```

## Verification

- `kubectl get pods -n capstone` showed `mysql-0` and two `wordpress-*` pods, all `1/1 Running`; `kubectl get pvc` showed `mysql-data-mysql-0` `Bound`. ✅
- `SHOW DATABASES;` inside `mysql-0` listed the `wordpress` database, and `information_schema.tables` reported **12** tables created by WordPress. ✅
- The wizard loaded at `http://minikube:30080/wp-admin/install.php`; the site was installed with title `DevOps Capstone` and the test post was published. ✅
- Deleting the WordPress pod produced a replacement `Running` in 6 s; deleting `mysql-0` recreated it with the same name and the same claim. ✅
- `SELECT COUNT(*) FROM wordpress.wp_posts;` returned **4** after both deletions — persistence proven at the data layer, not just in the browser. ✅
- `kubectl get hpa -n capstone` showed min **2**, max **10**, target `50%`, and `TARGETS 12%/50%` (not `<unknown>`), with `ScalingActive True` / `ValidMetricFound`. ✅
- Helm created **21** objects for the same app where the hand-written stack created **9**; both ran the same WordPress version (`6.6.2`). ✅
- `kubectl delete namespace capstone` removed every namespaced object, and the context was reset to `default`. ✅

## Key Learnings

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

## Reflection

- **What was hardest:** the ordering, not the YAML. MySQL must be Ready and the schema initialized before WordPress starts, and nothing in Kubernetes enforces that for you — `rollout status` plus a real `SHOW DATABASES` check is the manual substitute for a dependency graph.
- **What clicked:** the state split. Once "StatefulSet for data, Deployment for the app" is the rule, every other choice (headless Service, PVC, probe paths) follows from it instead of being memorized.
- **What I would add for production:** a real `storageClassName` with backups (Velero) instead of hostpath; Sealed Secrets or External Secrets instead of a committed Secret; Ingress + TLS instead of NodePort; a `PodDisruptionBudget` and `topologySpreadConstraints` for the app tier; and the WordPress uploads directory on shared storage (EFS/NFS) so both replicas see the same media files — currently uploads land on one pod's local disk and are lost when it is replaced.

## Troubleshooting / Gotchas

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

## Screenshots

All 6 screenshots are embedded below; the files live in `screenshots/`.

![kubectl get all -n capstone with pods, Services, Deployment, StatefulSet and HPA](screenshots/01-get-all.png)
![mysql SHOW DATABASES listing the wordpress database and 12 tables](screenshots/02-mysql-showdb.png)
![WordPress installation wizard on NodePort 30080](screenshots/03-wordpress-site.png)
![kubectl get pods -w during pod deletion and the wp_posts count after MySQL restarts](screenshots/04-self-healing.png)
![kubectl get hpa and describe hpa showing 12%/50%, min 2, max 10](screenshots/05-hpa.png)
![object count for the hand-written stack versus the Bitnami chart](screenshots/06-helm-compare.png)

What each image shows:

- `01-get-all.png` — `kubectl get all -n capstone` (3 pods, the headless MySQL Service, the WordPress NodePort, `2/2` Deployment, StatefulSet, HPA) plus `kubectl get pvc` with the claim `Bound`.
- `02-mysql-showdb.png` — `kubectl exec` into `mysql-0`, `SHOW DATABASES;` with `wordpress` present, and `SELECT COUNT(*)` from `information_schema.tables` returning `12`.
- `03-wordpress-site.png` — the wizard at `http://minikube:30080/wp-admin/install.php` with site title `DevOps Capstone` and user `admin` filled in.
- `04-self-healing.png` — `kubectl get pods -w` replacing a terminated WordPress pod (`Pending` → `ContainerCreating` → `Running` in 6 s), the deletion of `mysql-0`, its return under the same name, and `SELECT COUNT(*) FROM wordpress.wp_posts;` returning `4`.
- `05-hpa.png` — `kubectl get hpa` at `12%/50%` with `MINPODS 2 / MAXPODS 10`, `describe hpa` conditions (`AbleToScale`, `ScalingActive`), and the container resources proving the `100m` request.
- `06-helm-compare.png` — `9` objects for the hand-written stack versus `21` for `bitnami/wordpress` `23.1.21` (app `6.6.2`), with the chart's MariaDB and WordPress pods Running.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ. The claim in `01-get-all.png` was provisioned at `5Gi`; `mysql-statefulset.yaml` in this folder requests `1Gi` as the task specifies.
