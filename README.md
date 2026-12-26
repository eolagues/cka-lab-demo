# CKA Lab — Demo

A short demo of the CKA practice lab on Cisco dCloud, for internal showcases. It runs on the same 11-VM topology as the full lab (dCloud lab **demo**), but the simulator only shows **6 questions**, so a full run takes minutes instead of two hours.

> Full lab and complete manual: [cka-lab-dcloud](https://github.com/eolagues/cka-lab-dcloud).

---

## 1. How to get in

1. Start the dCloud session of the **demo** lab.
2. In the session, open **Details → VPN Connection** and connect with **Cisco Secure Client** using the VPN details of that session.
3. Open the portal in your browser:

   ```
   https://198.18.130.10      (self-signed certificate: Advanced → Proceed)
   http://198.18.130.10
   ```

4. Open **Lab status** and confirm everything is green, then open the **Simulator**.

> VPN credentials change with every dCloud session. Never upload them to GitHub.

## 2. The demo questions

| # | Topic | Where it runs | What you do |
|---|---|---|---|
| 1 | Deployment upgrade | `kubectl config use-context k8s` | Create `nginx-app` (3 replicas, `nginx:1.11.10-alpine`), rolling update to `1.11.13-alpine`, then roll back |
| 2 | Ingress | `ssh k8s-master-0` | Ingress `echo` in `sound-repeater` exposing `echoserver-service:8080` on `http://example.org/echo` |
| 3 | Helm | `ssh k8s-master-0` | Add the Argo CD Helm repo as `argo` and template chart `7.7.3` for `argocd` without CRDs into `~/argo-helm.yaml` |
| 4 | HPA | `ssh k8s-master-0` | HPA `apache-server` in `autoscale`: 50% CPU, 1–4 pods, 30 s scale-down stabilization window |
| 5 | Storage | `ssh wk8s-master-0` | Restore the MariaDB Deployment with a PVC `mariadb` (250Mi, RWO) bound to the existing retained PV |
| 6 | NetworkPolicy | `ssh k8s-master-0` | Apply the one sample policy from `~/netpol` that allows frontend → backend without being overly permissive |

Every question shows its context or node in a blue box: click the command to copy it and paste it in the terminal. On the other nodes you log in as `kubestronaut` with no password (`sudo -i` for root); type `exit` to return to `node-1`.

## 3. How to run the demo

1. **Lab status**: everything green.
2. **Simulator**: question on the left, **Terminal / Docs / Solution / Notes** on the right. The Docs tab has its own search box that opens results inside the pane.
3. Solve each question, then press **Check this question** (or **Check all** in the **Answer sheet**) to see each task turn green.
4. The **Solution** tab is hidden until you click *Show solution*, handy for walking through the answer during the demo.

## 4. What is in the demo lab

- `node-1` (198.18.130.10): web portal, web terminal, `kubectl` with all contexts, Ansible.
- Cluster A (`k8s-master-0`, `k8s-node-0`, `k8s-node-1`): Calico, metrics-server, ingress-nginx, cert-manager, Helm and the objects questions 1–4 and 6 need.
- Cluster B (`wk8s-master-0`, `wk8s-node-0`, `wk8s-node-1`): the retained MariaDB PV and `~/mariadb-deployment.yaml` for question 5.
- The rest of the VMs stay in the topology but are not used by the demo.
- Nothing is solved in advance: every question starts in its exam initial state.

## 5. Resetting after a demo

The answers you apply stay in the clusters. To start clean, end the dCloud session and start a new one from the saved **demo** lab.
