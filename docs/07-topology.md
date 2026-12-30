# Topology

## What you see in dCloud

When you open the session in dCloud, the diagram shows **only one server: Lab Access Web**. That server is `node-1`, where the web page and the terminal of the lab run.

<img src="images/session-view.png" alt="The session in dCloud" width="760">

The **Documentation** button at the top opens this guide.

## The hidden servers

The lab has 10 more servers. They are **hidden on purpose**, so you will not see them in your session. This is the full diagram:

<img src="images/topology.png" alt="Full topology with the hidden servers" width="760">

- **Green, visible:** Lab Access Web, the only server that appears in your session.
- **Orange, hidden:** the servers of the Kubernetes clusters. They are running, but they do not appear in your session.

You do not need to open the hidden servers from dCloud. You connect to them from the terminal of the simulator, with the `ssh` command of each question.

## All the servers

All the servers are on the network `198.18.128.0/18`, inside the dCloud session.

| Server | IP | Cluster | Role |
|---|---|---|---|
| `node-1` (**Lab Access Web** in dCloud) | 198.18.130.10 | - | Start point: web page, terminal and `kubectl` |
| `migk8s-cp-0` | 198.18.130.41 | `migk8s` | Single node (question 1) |
| `appk8s-cp-0` | 198.18.130.11 | `appk8s` | Control plane (question 2) |
| `appk8s-node-0` | 198.18.130.12 | `appk8s` | Worker |
| `appk8s-node-1` | 198.18.130.13 | `appk8s` | Worker |
| `opsk8s-cp-0` | 198.18.130.21 | `opsk8s` | Control plane (question 3) |
| `opsk8s-node-0` | 198.18.130.22 | `opsk8s` | Worker |
| `opsk8s-node-1` | 198.18.130.23 | `opsk8s` | Worker |
| `cnik8s-cp-0` | 198.18.130.51 | `cnik8s` | Single node (question 4) |
| `upgk8s-cp-0` | 198.18.130.32 | `upgk8s` | Single node (question 5) |
| `cri-node-0` | 198.18.130.31 | - | Not used in this demo |

## Users

| Where | User | How you log in |
|---|---|---|
| `node-1` | `cisco` | The Terminal tab is already logged in |
| The other servers | `kubestronaut` | `ssh <server>` from `node-1`, without a password |

`sudo -i` does not ask for a password on the servers of the questions.
