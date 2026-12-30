# Questions

| # | Question | Server | Tasks checked |
|---|---|---|---|
| 1 | Three Container share volume | `migk8s-cp-0` | 4 |
| 2 | Horizontal Pod Autoscaler (Memory utilization) | `appk8s-cp-0` | 3 |
| 3 | HTTPRoute | `opsk8s-cp-0` | 3 |
| 4 | StorageClass | `cnik8s-cp-0` | 4 |
| 5 | HELM (update repo) | `upgk8s-cp-0` | 2 |

Each question is on its own cluster, so what you do in one does not affect the others, and you can solve them in any order.

## What each one practices

- **Question 1:** a Pod with three containers that share a temporary volume, and an environment variable with the name of the node.
- **Question 2:** an autoscaler based on memory, from a file that already exists in `/root`.
- **Question 3:** splitting traffic between two Services with the Gateway API.
- **Question 4:** a StorageClass set as the default.
- **Question 5:** updating a Helm repository and upgrading a release.

The full text of each question is in the simulator, and the step-by-step answer is in its **Solution** tab.
