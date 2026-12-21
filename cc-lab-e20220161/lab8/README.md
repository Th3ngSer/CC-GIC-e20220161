# Cloud Lab 8 Submission — Cost Estimation

Following the [Lab 8 instructions](https://github.com/RathpiseyAlpha/ITC-I5GIC-CC/blob/main/labs/lab8/lab8-instruction.md) and [report template](https://github.com/RathpiseyAlpha/ITC-I5GIC-CC/blob/main/labs/lab8/README.md), I estimated a three-tier web application in **US West (Oregon)** with AWS Pricing Calculator.

- **Student name:** Pang Lythong
- **Student ID:** e20220161
- **Date completed:** 21 December 2026
- **Public estimate link:** [Open my AWS Pricing Calculator estimate](https://calculator.aws/#/estimate?utm_source=chatgpt.com&id=2fca22cc4779f20e0b7a25916d3686fd20427bb5)
- **CSV export:** [estimate.csv](estimate.csv)

## 1. Services added

My estimate contains an Application Load Balancer, an Amazon EC2 instance for the application, and an Amazon RDS for MySQL database. All three are in US West (Oregon). The calculator estimates **$368.73 per month** and **$4,424.76 for 12 months**, with no upfront cost.

![My Estimate showing Elastic Load Balancing, Amazon EC2, and Amazon RDS for MySQL](images/01-services-added.png)

## 2. Load balancer configuration

I added one Application Load Balancer with the description `LoadBalancer`. Its EC2 target traffic is 0.36 GB per hour, with 100 new connections per second, an average connection duration of 3 minutes, 400 requests per second, and 20 rule evaluations per request. Lambda target traffic was left blank. Its estimated cost is **$51.47 per month**.

The screenshot shows the load balancer after it was added. The configuration values are recorded in the calculator's [CSV export](estimate.csv) and the lab settings above.

![My Estimate after adding Elastic Load Balancing](images/02-load-balancer.png)

## 3. EC2 configuration

I selected Linux on a `t4g.small` instance with **On-Demand** pricing. The daily spike workload runs Monday through Friday with a baseline of 1 instance and a peak of 2 instances for the calculator's default peak duration of 8 hours 30 minutes. Each instance uses a **30 GB General Purpose SSD (`gp3`)** EBS volume. I included 50 GB per month of inbound Internet transfer and 200 GB per month of outbound Internet transfer. The EC2 estimate is **$32.19 per month** as shown in the calculator summary.

The screenshot shows EC2 after it was added. The instance, workload, storage, and transfer settings are recorded in the [CSV export](estimate.csv).

![My Estimate after adding Amazon EC2](images/03-ec2.png)

## 4. Cost summary

The database is one **`db.m6g.large` Amazon RDS for MySQL** instance with **Multi-AZ** deployment, **100 GB General Purpose SSD (`gp2`)** storage, and On-Demand pricing.

| Service | Monthly cost (USD) | 12-month cost (USD) |
|---|---:|---:|
| Elastic Load Balancing | $51.47 | $617.64 |
| Amazon EC2 | $32.19 | $386.31 |
| Amazon RDS for MySQL | $285.07 | $3,420.84 |
| **Total shown by calculator** | **$368.73** | **$4,424.76** |

The EC2 CSV row retains four decimal places for its monthly amount (`32.1925`), while the calculator displays `$32.19`. The three exported 12-month service rows add to **$4,424.79**, which is **$0.03 more** than the calculator's displayed total of **$4,424.76**. I have kept the displayed total and the individual CSV figures as exported.

![Estimate summary showing total and the three service costs](images/04-summary.png)

## 5. CSV export

The downloaded [estimate.csv](estimate.csv) contains the estimate summary, the service costs, and the configuration summaries for all three services. The screenshot shows the CSV open in LibreOffice Calc.

![Exported estimate CSV open in LibreOffice Calc](images/05-csv-export.png)

## 6. Shared link

I used the calculator's **Share** dialog to save the estimate. The screenshot shows the successful save message and the public link field. The full copied link is in the header of this report; the screenshot displays only part of the URL.

![Share dialog confirming the estimate was saved and showing the public link field](images/06-share-link.png)

## Questions

1. **Which service costs the most?** Amazon RDS for MySQL costs the most at **$285.07 per month**. The `db.m6g.large` database runs at 100% utilization, and its **Multi-AZ** deployment adds a standby database instance for availability.
2. **What changes with Single-AZ?** The RDS estimate would decrease because a Single-AZ deployment does not maintain the Multi-AZ standby. The trade-off is losing automatic failover to a standby in another Availability Zone. I did not record a Single-AZ price, so I cannot give a verified dollar difference; the saved estimate remains Multi-AZ.
3. **Why is Daily spike traffic cheaper than two instances all the time?** The second instance is needed only during weekday peaks. At other times, the estimate uses one baseline instance, which reduces billed instance-hours compared with running two instances continuously.
4. **Why estimate before deployment?** It shows likely monthly and yearly costs before resources start billing. This lets me compare configurations, identify the expensive database tier, and check whether the architecture fits the available budget.

## AI note

An AI assistant helped draft this report and checked the service settings and figures against my exported CSV and the six screenshots. I supplied the full public link separately. The Single-AZ comparison price was not available in those files, so I have left that point explicit rather than guessing.
