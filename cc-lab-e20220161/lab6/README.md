# Cloud Lab 6 Submission — S3 Events with AWS Lambda

- **Student name:** Poang Lythong
- **Student ID:** e20220161
- **Learner Lab user name:** `voclabs/user5623095-POANG_LYTHONG`
- **Bucket name:** `my-bucket-2510-0379-9009`
- **Date completed:** 13 December 2026
- **Region:** US East (N. Virginia), `us-east-1`

## Files sorted by type

I uploaded files with `.jpg`, `.pdf`, `.png`, and `.txt` extensions. The S3 event triggered `educative-lambda-function`, which copied each object into a folder named after its extension and deleted the original object. The bucket view shows the four resulting folders: `jpg/`, `pdf/`, `png/`, and `txt/`.

![S3 bucket organized into jpg, pdf, png, and txt folders](images/01-s3-organized.png)

## CloudWatch logs

The CloudWatch log stream shown for `/aws/lambda/educative-lambda-function` reports one file in each folder:

```text
We have 1 jpg file(s).
We have 1 pdf file(s).
We have 1 png file(s).
We have 1 txt file(s).
```

These lines were logged on 13 December 2026 at 07:00:55 UTC.

![CloudWatch log events showing one file of each type](images/02-cloudwatch-logs.png)

## Function code

My function code is in [lambda_function.py](lambda_function.py). It reads the bucket and object key from the S3 event, derives the lowercase file extension, copies the object to `<extension>/<filename>`, deletes the original key, counts objects under each folder prefix, and prints the counts. The `print` output appears in CloudWatch Logs.

## Questions

1. **What happens between Upload and the CloudWatch log line?** Amazon S3 stores the uploaded object and sends an ObjectCreated:Put event to the configured trigger. AWS Lambda invokes `educative-lambda-function` with the event details. Using its `LabRole` permissions, the function copies the object into its type folder, deletes the original, lists the bucket objects, and prints the counts. Amazon CloudWatch Logs receives the function's output.

2. **Why listen only for PUT events?** The function copies objects into the same bucket. A copy creates another S3 object creation event. A trigger for all object creation events would invoke the function again for its own copy, causing repeated or failed invocations. Restricting the trigger to PUT events lets uploads start the function without triggering it again on the copy operation.

3. **Which permissions does `LabRole` need?** It needs S3 access to read and copy objects, write the new object, delete the original, and list objects in the bucket. It also needs CloudWatch Logs permissions to create log streams and write log events.

4. **Who runs the code, and what do I pay for?** AWS Lambda runs the function on AWS managed infrastructure, so I do not manage a server. Lambda charges based on requests and execution duration, subject to its pricing and free tier. S3 storage and requests may also incur charges.

## AI note

I used AI to help draft this report. I checked the description against [lambda_function.py](lambda_function.py) and the S3 and CloudWatch screenshots above.

## Clean up

- [ ] Lambda function deleted.
- [ ] S3 bucket emptied and deleted.

The cleanup boxes are left unchecked because the repository files do not show whether those resources have been deleted.
