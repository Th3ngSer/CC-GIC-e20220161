# Cloud Lab 7 Submission — API Gateway and DynamoDB

Following the [Lab 7 instructions](https://github.com/RathpiseyAlpha/ITC-I5GIC-CC/blob/main/labs/lab7/lab7-instruction.md) and [report template](https://github.com/RathpiseyAlpha/ITC-I5GIC-CC/blob/main/labs/lab7/README.md).

- **Student name:** Pang Lythong
- **Student ID:** e20220161
- **Learner Lab user name:** `voclabs/user5623095=PANG_LYTHONG`
- **Lab work date:** 16–17 December 2026
- **Region:** `us-east-1`

## 1. DynamoDB table

I created the `Fruits` table with `Name` (String) as the partition key and `Color` (String) as the sort key. Its status was Active.

![Fruits DynamoDB table with Name and Color keys and Active status](images/01-dynamodb-table.png)

## 2. Table items

I populated the table with three items: `Apple / Green / Sour`, `Apple / Red / Sweet`, and `Lemon / Yellow / Sour`. The console returned all three.

![Three items in the Fruits table with Name, Color, and Flavor](images/02-dynamodb-items.png)

## 3. REST API resources

I created the regional REST API `FruitsAPI` with `POST /fruit` and `GET /fruit/{name}`. Both methods use AWS service integrations with DynamoDB.

![FruitsAPI resources showing POST on fruit and GET on fruit name](images/03-api-resources.png)

## 4. GET mapping template

The GET integration calls DynamoDB `GetItem`. The template maps the URL path's `name` and query string's `color` into the two-part key:

```vtl
{
    "TableName": "Fruits",
    "Key": {
        "Name": {"S": "$input.params('name')"},
        "Color": {"S": "$input.params('color')"}
    }
}
```

The Integration request screenshot shows the `application/json` template and both parameter mappings.

![GET integration request with the application/json mapping template](images/04-get-mapping-template.png)

## 5. POST /fruit

I sent `{"name":"Grapes","color":"Green","flavor":"Sour"}` to `POST /fruit`. The API returned HTTP 200 with `{}`. A follow-up GET returned `Grapes / Green / Sour`, confirming it was stored.

![CloudShell POST request for Grapes and successful GET verification](images/05-post-request.png)

## 6. GET /fruit/{name}

I ran `get_fruit.py` in CloudShell. `GET /fruit/Apple?color=Red` returned `Apple / Red / Sweet`.

![CloudShell GET request returning Apple Red Sweet](images/06-get-request.png)

## 7. Stage and Invoke URL

I deployed `FruitsAPI` to the `v1` stage. Its Invoke URL is:

`https://ynj6zsz0n6.execute-api.us-east-1.amazonaws.com/v1`

![API Gateway v1 stage with the Invoke URL](images/07-stage.png)

## Scripts

- [`populate_table.py`](populate_table.py) inserts the three starting items into `Fruits`.
- [`get_fruit.py`](get_fruit.py) fetches `Apple / Red` through the API.
- [`add_fruit.py`](add_fruit.py) adds `Grapes / Green / Sour` and fetches it again.

The scripts use CloudShell's AWS credentials or the API Invoke URL. They contain no access keys.

## Questions

1. **Why can `Apple / Red` and `Apple / Green` coexist?** The primary key combines `Name` and `Color`. The names match, but the colors differ, so they are separate items.
2. **Why does the API's GET method send POST to DynamoDB?** The client uses HTTP GET, but API Gateway invokes DynamoDB's `GetItem` action with an HTTP POST request containing a JSON key.
3. **What does the GET mapping template do?** It creates the JSON expected by `GetItem`: `TableName` is `Fruits`; `Name` comes from `{name}`; `Color` comes from `?color=...`. Both key values are DynamoDB strings (`S`).
4. **What happened without `color`?** I ran `curl -i 'https://ynj6zsz0n6.execute-api.us-east-1.amazonaws.com/v1/fruit/Apple'` in CloudShell. The HTTP status was **200**, but the JSON body contained a DynamoDB `ValidationException`: `The AttributeValue for a key attribute cannot contain an empty string value. Key: Color`. The GET mapping supplied an empty `Color` because the query parameter was missing, and DynamoDB rejected the incomplete key. The HTTP 200 status did not mean the lookup succeeded. A [request validator](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-method-request-validation.html) configured for required query parameters would reject the request before the DynamoDB integration.
5. **One advantage and one limit of direct integration:** Simple reads and writes need no separate server or Lambda function to maintain. Complex validation and business rules are harder to express with mapping templates alone.

## Problems and how I solved them

The first image intended for the GET mapping template showed method test logs instead of the template. I replaced it with the Integration request screenshot. The POST screenshot had an extra period in its filename; I corrected it to `05-post-request.png`.

## AI note

An AI assistant helped organize this report and check the screenshots against the lab requirements. I verified the table items, API methods, GET mapping template, stage URL, and successful request results against my own screenshots. I also verified the missing-`color` result against the CloudShell `curl` output.

## Clean up

All seven screenshots have been captured. Delete the API and table if they are no longer needed. Their deletion has not been verified.

- [ ] `FruitsAPI` deleted.
- [ ] `Fruits` table deleted.
