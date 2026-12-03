## Day 08 — Cloud Deployment & Log Management

**Task**

- Launch a cloud instance (AWS EC2) and connect over SSH
- Install Nginx, open port 80, prove page loads from internet
- Extract Nginx logs to `nginx-logs.txt` and download with `scp`
- Install Docker and serve site from Nginx container (optional extension)

![ec2-launch-instance](images/ec2-launch-instance.png)

*Figure 08.1 — ec2-launch-instance*

### Solution (detailed)

#### Step 1 - Connect to EC2

Connected securely to my Ubuntu EC2 instance using SSH.
> Amazon Linux par: `ssh -i "miya.pem" ec2-user@<your-instance-ip>`

PEM Downloads folder me thi, isliye pehle `cd ~/Downloads` karna pada - warna SCP/SSH `No such file` deta hai.

![ec2-ami-selection](images/ec2-ami-selection.png)

*Figure 08.2 — ec2-ami-selection*

#### Step 2 - Update packages

Updated package information from Ubuntu repositories.
> Amazon Linux par: `sudo dnf update -y`

![ec2-instance-type](images/ec2-instance-type.png)

*Figure 08.3 — ec2-instance-type*

#### Step 3 - Install Nginx

Installed the Nginx web server.
> Amazon Linux par: `sudo dnf install -y nginx && sudo systemctl enable --now nginx`

![ec2-security-group](images/ec2-security-group.png)

*Figure 08.4 — ec2-security-group*

#### Step 4 - Verify Nginx is running

Checked that the Nginx service was running successfully - `Active: active (running)`.

![ec2-instances-list-1](images/ec2-instances-list-1.png)

*Figure 08.5 — ec2-instances-list-1*

#### Step 5 - Verify installed package

Confirmed that Nginx was installed and viewed package details (version, status, description).
> Amazon Linux par: `rpm -q nginx` / `dnf list installed | grep nginx`

![ec2-instances-list-2](images/ec2-instances-list-2.png)

*Figure 08.6 — ec2-instances-list-2*

#### Step 6 - Create custom web page (nano + tee, dono tarike)

Pehle sahi location par jao, phir edit karo:
Option A - nano se (beginner-friendly):
Option B - ek command me (jo maine chalaya):
Modified the default Nginx page with my own content.
> Amazon Linux par docroot alag hai: `cd /usr/share/nginx/html` phir `sudo nano index.html`, aur SELinux fix `sudo restorecon -v index.html`.

![ssh-connection](images/ssh-connection.png)

*Figure 08.7 — ssh-connection*

Verify (native Nginx page):

#### Step 7 - View running services

Displayed currently running services on the server (nginx list me `loaded active running` dikha).

![ssh-hostkey-prompt](images/ssh-hostkey-prompt.png)

*Figure 08.8 — ssh-hostkey-prompt*

#### Step 8 - View Nginx logs

Viewed the latest 20 Nginx log entries (systemd journal se).
> Note: native package install par logs do jagah milte hain - `journalctl -u nginx` (service log) aur `/var/log/nginx/access.log` + `error.log` (request log). Docker wale nginx me `sudo docker logs nginx-web`.

![ssh-hostkey-dialog](images/ssh-hostkey-dialog.png)

*Figure 08.9 — ssh-hostkey-dialog*

#### Step 9 - Save logs to file

Saved the logs to a file. File-based request logs bhi chahiye to:

![ssh-verify-os](images/ssh-verify-os.png)

*Figure 08.10 — ssh-verify-os*

#### Step 10 - Verify log file

Verified the file and checked its contents (`-rw-rw-r--` + log lines dikhe).

![dnf-update](images/dnf-update.png)

*Figure 08.11 — dnf-update*

#### Step 11 - Download log file to local machine

Local machine par (PEM wale folder se):
Downloaded the log file from EC2 to my local machine.
> Amazon Linux par user badal jata: `scp -i "miya.pem" ec2-user@<ip>:~/nginx-logs.txt .`

![nginx-install](images/nginx-install.png)

*Figure 08.12 — nginx-install*

#### Step 12 - Docker extension (optional)

### Output

Browser native phase me: `http://<public-ip>` -> "Shubham Mane" wali page.
Browser Docker phase me: `http://<public-ip>` -> "Day 08/90 - Cloud Deployment / Nginx Running in Docker" wali page.

![nginx-log-commands](images/nginx-log-commands.png)

*Figure 08.13 — nginx-log-commands*

Deliverables in this folder: `day-08-cloud-deployment.md` (this file), `nginx-logs.txt`, `images/`.

![nginx-log-collection](images/nginx-log-collection.png)

*Figure 08.14 — nginx-log-collection*

### Challenges Faced

- SCP initially failed because the PEM file was not in my current directory.
- I mistakenly tried to create the web page in the wrong location.

![nginx-access-log](images/nginx-access-log.png)

*Figure 08.15 — nginx-access-log*

#### Solution

- Navigated to the Downloads folder where the PEM file was stored (`cd ~/Downloads`).
- Used the correct Nginx web root directory: `/var/www/html` (Ubuntu). Amazon Linux par `/usr/share/nginx/html` hota + `restorecon` chahiye.
- Extra: Docker me port 80 busy mila to `sudo systemctl stop nginx` karke container chalaya; SELinux (AL only) 403 aaye to `:ro,z` mount flag use karo.

![docker-nginx](images/docker-nginx.png)

*Figure 08.16 — docker-nginx*

### What I Learned

- How to connect to an EC2 instance using SSH (PEM path + user `ubuntu` vs `ec2-user`).
- How to install and verify Nginx (`systemctl status`, `nginx -t`, `curl -I`).
- How to check installed packages using `dpkg` (Debian/Ubuntu) vs `rpm`/`dnf` (Amazon Linux).
- How to view service logs using `journalctl` + request logs via `/var/log/nginx/`.
- How to transfer files securely using SCP (PEM same folder me hona chahiye).
- Basic web server deployment and log management; docroot OS ke hisaab se badalta hai.

![nginx-webpage](images/nginx-webpage.png)

*Figure 08.17 — nginx-webpage*

**Code for this day:** none — notes, planning or terminal-only practice.

**Output for this day:** [`nginx-logs.txt`](output/nginx-logs.txt)


---


<a id="day-09-linux-user-group-management-challenge"></a>
