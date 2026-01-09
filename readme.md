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
