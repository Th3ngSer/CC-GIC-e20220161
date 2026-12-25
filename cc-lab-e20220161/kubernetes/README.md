# Kubernetes and Amazon EKS lab

- Student name: Pang Lythong
- Student ID: e20220161
- Part 1 date: 25 December 2026
- Part 2 status: Pending Amazon EKS work

This repository contains the local Kubernetes work for [Part 1 of the lab](https://github.com/RathpiseyAlpha/ITC-I5GIC-CC/blob/main/labs/kubernetes/kubernetes-instruction.md). The application and manifests currently describe **v2**. Part 2 and its five AWS screenshots are still pending.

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

Not started in this report. Add the Learner Lab user name and AWS evidence after completing the EKS tasks.

### 5. EKS cluster

_Add `images/05-eks-cluster.png`._

### 6. Image in ECR

_Add `images/06-ecr-image.png`._

### 7. Nodes

_Add `images/07-eks-nodes.png`._

### 8. Application on AWS

- Web address: _Add the load balancer URL_
- Tested by: _Add whether you worked alone or with a team and the tests passed_

_Add `images/08-load-balancer.png`._

### 9. High availability

_Record which node was drained and where its pods moved. Add `images/09-node-drain.png`._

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

No issues are recorded for Part 1. Add any issues encountered during Part 2 here.

## Clean up

- [ ] Delete the Kubernetes application and confirm its AWS load balancer is gone.
- [ ] Delete the EKS node group and cluster.
- [ ] Delete the ECR repository.
- [ ] Confirm no lab EC2 nodes remain running.
- [ ] Delete the local application and stop the Docker Desktop cluster.
