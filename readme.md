cli commands for aws
   buscket-name financial-agent-docs-<your-account-id>
   region  us-east-2
Create Bucket via AWS CLI
    aws s3api create-bucket \
  --bucket financial-agent-docs-your-account-id \
  --region us-east-2 \
  --create-bucket-configuration LocationConstraint=us-east-2
To check the buckets in aws using cli
    aws s3 ls
To create a folder in aws bucket 
    aws s3api put-object --bucket financial-agent-docs-your-account-id --key trading_docs/
To upload all the file recursively 
    aws s3 cp ./tradingdocs/ s3://financial-agent-docs-<your-account-id>/trading_docs/ --recursive


create a Opensearch serverless vectore store

financial-agent/
├── data/
│   ├── trading_docs/
│   ├── company_reports/
│   ├── market_news/
│
├── rag/
│   ├── ingest.py
│   ├── chunker.py
│
├── requirements.txt

data/trading_docs/      → strategy, technical, alpha PDFs
data/company_reports/   → 10-K / 10-Q PDFs
data/market_news/       → market articles PDFs

What We Are Creating

Collection type: Vector search

Name: financial-agent-vectors

Index: financial-docs

Embedding dimension: 1536 (Bedrock Titan embeddings)

STEP 2.1: Create OpenSearch Serverless Collection
Console steps (recommended for first time)

Go to Amazon OpenSearch

Left menu → Serverless

Click Create collection

Choose Vector search

Collection name:

financial-agent-vectors


Description:

Vector store for financial RAG agent


Click Create

Takes ~2–3 minutes.

STEP 2.2: Create Security Policies (IMPORTANT)

OpenSearch Serverless requires 3 policies.

(A) Encryption Policy

Go to Security → Encryption

Create policy:

Name: financial-agent-encryption

Apply to collection: financial-agent-vectors

Use AWS-owned key ✅

Save

(B) Network Policy

Go to Security → Network

Create policy:

Name: financial-agent-network

Access: Public (for now; we’ll lock later)

Resource: financial-agent-vectors

Save

(C) Data Access Policy (CRITICAL)

This allows your Lambdas to read/write vectors.

Go to Security → Data access

Create policy:

Name: financial-agent-access

Principal:

arn:aws:iam::<account-id>:role/<your-lambda-role-name>


(same role your agent Lambda uses)

Permissions:

aoss:CreateIndex

aoss:UpdateIndex

aoss:DescribeIndex

aoss:ReadDocument

aoss:WriteDocument

Resource:

collection/financial-agent-vectors
index/financial-docs/*


Save

This step is mandatory or embeddings will fail later.

 STEP 2.3: Note These Values (You’ll Need Them)

After creation, copy:

Collection endpoint
Looks like:

https://xxxxx.us-east-2.aoss.amazonaws.com
