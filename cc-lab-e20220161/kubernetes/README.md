# Kubernetes and Amazon EKS lab

- Student name: Pang Lythong
- Student ID: e20220161
- Part 1 date: 25 December 2026
- Part 2 dates: 25–26 December 2026
- Learner Lab user: `voclabs/user5623095=PANG_LYTHONG`
- AWS Region: `us-east-1` (US East, N. Virginia)

This report follows the [Kubernetes and Amazon EKS lab instructions](https://github.com/RathpiseyAlpha/ITC-I5GIC-CC/blob/main/labs/kubernetes/kubernetes-instruction.md) and its [submission template](https://github.com/RathpiseyAlpha/ITC-I5GIC-CC/blob/main/labs/kubernetes/README.md). All nine required screenshot files are in `images/`. The saved application and Deployment manifest describe **local v2**; the EKS deployment used the v2 image in ECR and a team code supplied during the game.

## Part 1: Kubernetes on my computer

### 1. Local cluster

Docker Desktop shows an active single-node `kubeadm` cluster. The `docker-desktop` node is Ready, and the `tickets-web` Deployment is Available with **3/3** pods running. The Service exposes port 8080.

![Docker Desktop Kubernetes view with three running tickets-web pods](images/01-local-cluster.png)

### 2. Version 1 in the browser

The first browser check at `localhost:8080` shows **Campus Tickets v1**, student ID `e20220161`, pod `tickets-web-556ff9b7-qpltz`, and node `docker-desktop`.

![Campus Tickets v1 served locally](images/02-local-v1.png)

### 3. Self-healing

I deleted pod `tickets-web-556ff9b7-qpltz` with `kubectl delete pod`. The next `kubectl get pods` shows the replacement `tickets-web-556ff9b7-w2mfm` running alongside the two surviving pods. This restored the desired replica count of three.

![Terminal showing the deleted pod and its running replacement](images/03-self-healing.png)

### 4. Version 2 in the browser

After updating the NGINX template and Deployment image to `v2`, the browser shows **Campus Tickets v2** on `localhost:8080`, with student ID `e20220161`, pod `tickets-web-7d5966b48-pxb4c`, and node `docker-desktop`.

![Campus Tickets v2 served locally](images/04-local-v2.png)

The four screenshots cover the required Part 1 screenshot evidence. Scaling to five pods and rolling back to v1 are lab steps, but their results are not recorded in the files here.

### Run the saved v2 files locally

With Docker Desktop Kubernetes enabled and the `docker-desktop` context selected:

```bash
docker build -t tickets-web:v2 app
kubectl apply -f k8s/
kubectl rollout status deployment/tickets-web
kubectl get pods,services
curl http://localhost:8080/whoami
```

The saved v2 files were also applied successfully, and `/whoami` returned the v2 response:

![Successful v2 rollout and whoami response](images/Run-saved-V2.png)

## Part 2: Amazon EKS

The same Campus Tickets application was moved to the `tickets-eks` cluster in the Learner Lab. The v2 image was pushed to ECR so the EKS nodes could pull it, and a `LoadBalancer` Service provided an external address. The console screenshots show the Learner Lab user named above.

| Setting | Local Kubernetes | Amazon EKS |
| --- | --- | --- |
| Container image | `tickets-web:v2` | `251003799009.dkr.ecr.us-east-1.amazonaws.com/tickets-web:v2` |
| Nodes | One `docker-desktop` node | Two Ready EC2 nodes in `tickets-nodes` |
| Service address | `localhost:8080` | Load balancer DNS name on port `8080` |
| Team code | `none` in the saved manifest | The game verified update code `T11-9077` on every AWS pod |

The saved `k8s/deployment.yaml` retains the local image name and `TEAM_CODE: none`. To deploy it on EKS, change the image to the ECR URI and set the team's current game code before applying it. Game scaling and code changes were made in the live AWS deployment; the saved local manifest still specifies three replicas.

### 5. EKS cluster

The `tickets-eks` cluster is **Active** in `us-east-1`, uses Kubernetes 1.37, and shows two nodes and zero node health issues.

![Active tickets-eks cluster in the Learner Lab](images/05-eks-cluster.png)

### 6. Image in ECR

The private ECR repository `tickets-web` contains the **v2** image at `251003799009.dkr.ecr.us-east-1.amazonaws.com/tickets-web:v2`.

![ECR tickets-web image details showing the v2 tag and URI](images/06-ecr-image.png)

### 7. Nodes

The managed node group `tickets-nodes` is **Active** with zero node health issues. Both `t3.medium` EC2 nodes are **Ready**:

- `ip-172-31-10-121.ec2.internal`
- `ip-172-31-94-138.ec2.internal`

![EKS Compute view showing two Ready nodes in the active tickets-nodes group](images/07-eks-nodes.png)

### 8. Application on AWS

The `tickets-web` Service created an internet-facing Classic Load Balancer. The EC2 console shows **2 of 2 instances in service**. Its DNS name matches the address entered in the game:

`http://abbbdcb910bd34863a10693bd57219e6-832140184.us-east-1.elb.amazonaws.com:8080`

The game screenshot shows that this address answered with the team's code and continued answering through the first six tests. The game still marked clean-up as **Now** when the screenshot was taken.

![Internet-facing load balancer with matching DNS name and two instances in service](images/08-load-balancer.png)

### Team game: Room 20, Player 11

The supplied game screenshot shows **6 of 7 tests passed** for player Pang Lythong. These are results at the time of that screenshot, not a claim that clean-up has finished.

| Test | Game result | Evidence shown in the game |
| --- | --- | --- |
| Online | Passed | The page answered with the team code. |
| Load spreading | Passed | Three pods answered at one address. |
| Self-healing | Passed | A deleted pod was replaced while the address stayed the same. |
| Scaling | Passed | Five pods answered at one address. |
| Update without downtime | Passed | `T11-9077` was live on every pod; none of 400 requests was missed. |
| Node drain | Passed | All five pods moved to one node while the page kept answering. |
| Clean-up | Pending | The game displayed **Now** and the page still answered. |

The later CloudShell screenshot shows all five game pods running on `ip-172-31-10-121.ec2.internal` after `ip-172-31-94-138.ec2.internal` was drained. It also shows the drained node uncordoned and both nodes Ready.

![Five game pods on one node after draining the other node](images/game-node-drain.png)

The game displayed **0 of 4 console pictures found** for `05-eks-cluster.png` through `08-load-balancer.png` when its screenshot was taken. Those four files are included in this submission. After the push, refresh the game and check that it detects them. Capture all required evidence before performing clean-up.

### 9. High availability

For the lab's Task 10, I drained `ip-172-31-5-178.ec2.internal` with `--ignore-daemonsets --delete-emptydir-data`. Before the drain, that node ran one `tickets-web` pod and the other two were on `ip-172-31-82-214.ec2.internal`. The screenshot shows the drain command, the replacement pod and all three pods **1/1 Running** on the remaining node afterward. A `/whoami` request through the load balancer still returned v2, student ID `e20220161`, and the then-current team code `T11-B9RF`.

CloudShell retried some system-pod evictions because of disruption budgets, then reported the node drained. This is an earlier capture with different EC2 node names from the updated Compute screenshot. The separate game screenshot above records the later five-pod node-drain test.

![CloudShell showing three pods before and after the lab node drain](images/09-node-drain.png)

## Files

- [NGINX template](app/default.conf.template)
- [Dockerfile](app/Dockerfile)
- [Deployment](k8s/deployment.yaml)
- [Service](k8s/service.yaml)

## Questions

1. **Why did the deleted pod reappear?** The Deployment specifies the desired replica count. Its ReplicaSet controller notices when fewer pods match and creates a replacement.
2. **Why would five pods become three after applying v2?** Scaling changes the live Deployment, while `deployment.yaml` still declares three replicas. Applying it restores that declared count. Set `replicas: 5` in the file to keep five.
3. **How did the readiness probe help the update?** Kubernetes checks `/whoami` on each new pod and adds it to Service traffic only after that endpoint succeeds.
4. **What did the Service create?** Locally, Docker Desktop exposes the LoadBalancer Service on `localhost`. On EKS, AWS provisions an external load balancer with a DNS name.
5. **EKS versus ECS on Fargate:** With this EKS setup, we manage the node group and its EC2 capacity. Fargate manages the compute hosts. Kubernetes provides portable Deployment and Service definitions across the local cluster and EKS.

## Problems and solutions

No issues are recorded for Part 1. During the node drain, CloudShell retried evictions of some system pods because of their disruption budgets; the drain completed and the game confirmed the page kept answering. The updated console screenshots show two Ready nodes, zero node health issues, and two of two load balancer instances in service. The game had not detected the four required console screenshots at the time of the supplied game screenshot; check its count again after this commit is pushed.

## Clean up

- [ ] After the game finds screenshots `05`–`08`, delete the Kubernetes application with `kubectl delete -f k8s/` and confirm its AWS load balancer is gone. This is the game's seventh test.
- [ ] Delete the EKS node group and cluster.
- [ ] Delete the ECR repository.
- [ ] Confirm no lab EC2 nodes remain running.
- [ ] Delete the local application and stop the Docker Desktop cluster.
