# Kubernetes and Amazon EKS lab

- Student name: Pang Lythong
- Student ID: e20220161
- Part 1 date: 25 December 2026
- Part 2 dates: 25–26 December 2026
- Learner Lab user: `voclabs/user5623095=PANG_LYTHONG`
- AWS Region: `us-east-1` (US East, N. Virginia)

This repository documents both parts of the [Kubernetes and Amazon EKS lab](https://github.com/RathpiseyAlpha/ITC-I5GIC-CC/blob/main/labs/kubernetes/kubernetes-instruction.md). All nine requested screenshots are included. The checked-in application and Deployment manifest describe the **local v2** image; the CloudShell copy used the ECR image for EKS.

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
| Team code | `none` in the checked-in manifest | `T11-B9RF` in the AWS `/whoami` response |

The checked-in `k8s/deployment.yaml` retains the local image name and team code. Its image reference must be changed to the ECR URI when deploying it on EKS.

### 5. EKS cluster

The `tickets-eks` cluster is **Active** in `us-east-1` and uses Kubernetes 1.37. The screenshot was taken while the `tickets-nodes` node group was still being created; the later node screenshot shows the node group active.

![Active tickets-eks cluster in the Learner Lab](images/05-eks-cluster.png)

### 6. Image in ECR

The private ECR repository `tickets-web` contains the **v2** image. The CloudShell output shows a successful `docker push` to `251003799009.dkr.ecr.us-east-1.amazonaws.com/tickets-web:v2`; the ECR Images tab lists the tag.

![ECR tickets-web repository with the v2 image and successful push](images/06-ecr-image.png)

### 7. Nodes

The managed node group `tickets-nodes` is **ACTIVE** with no reported health issues. Both EC2 nodes are **Ready**:

- `ip-172-31-5-178.ec2.internal`
- `ip-172-31-82-214.ec2.internal`

![EKS Compute view and CloudShell showing two Ready nodes](images/07-eks-nodes.png)

### 8. Application on AWS

The `tickets-web` Service created an internet-facing Classic Load Balancer. Its DNS name in the EC2 console is the application's AWS address:

`http://abbbdcb910bd34863a10693bd57219e6-832140184.us-east-1.elb.amazonaws.com:8080`

The CloudShell `curl` check in the node-drain screenshot returned `v2`, student ID `e20220161`, a pod name, an EC2 node name, and team code `T11-B9RF`. This confirms that the endpoint answered during that check. Results from the instructor's full team test are not recorded here. At the moment of the load balancer screenshot, its console showed **1 of 2 instances in service**; a later target health check is not included.

![Internet-facing load balancer and its DNS name](images/08-load-balancer.png)

### 9. High availability

I drained `ip-172-31-5-178.ec2.internal` with `--ignore-daemonsets --delete-emptydir-data`. Before the drain, it ran pod `tickets-web-78b4fb6f54-9cpkp`; the other two application pods were on `ip-172-31-82-214.ec2.internal`. Afterward, the replacement pod `tickets-web-78b4fb6f54-fgm2j` and the other two pods were all **1/1 Running** on `ip-172-31-82-214.ec2.internal`. The Deployment reported a successful rollout, and `/whoami` still returned v2 through the load balancer.

CloudShell showed temporary pod-disruption-budget warnings while evicting system pods, then reported `node/ip-172-31-5-178.ec2.internal drained`. An `uncordon` command and final cleanup are not shown in the provided evidence.

![CloudShell showing pods before and after the node drain](images/09-node-drain.png)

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

No issues are recorded for Part 1. During Part 2, the cluster screenshot was captured while the node group was still being created and showed two node health issues. The later Compute screenshot shows an ACTIVE node group, two Ready nodes, and zero node health issues. The drain briefly retried evictions because of system pod disruption budgets; it eventually completed and the application still answered. The load balancer screenshot showed only one of two instances in service, so the health of its second target remains unverified in this report.

## Clean up

- [ ] Delete the Kubernetes application and confirm its AWS load balancer is gone.
- [ ] Delete the EKS node group and cluster.
- [ ] Delete the ECR repository.
- [ ] Confirm no lab EC2 nodes remain running.
- [ ] Delete the local application and stop the Docker Desktop cluster.
