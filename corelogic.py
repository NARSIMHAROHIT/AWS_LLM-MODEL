import os, json, boto3, faiss
from pypdf import PdfReader
import numpy as np

s3 = boto3.client("s3")
brt = boto3.client("bedrock-runtime")

EFS = os.environ["EFS_PATH"]
INDEX_PATH = f"{EFS}/faiss.index"
META_PATH  = f"{EFS}/meta.json"

def embed(texts):
    embs = []
    for t in texts:
        r = brt.invoke_model(
            modelId=os.environ["EMBED_MODEL"],
            body=json.dumps({"inputText": t})
        )
        embs.append(json.loads(r["body"].read())["embedding"])
    return np.array(embs).astype("float32")

def read_pdf_bytes(b):
    reader = PdfReader(b)
    return "\n".join(p.extract_text() or "" for p in reader.pages)

def chunk(txt, size=900, overlap=150):
    out=[]; i=0
    while i < len(txt):
        out.append(txt[i:i+size])
        i += size-overlap
    return out

def lambda_handler(event, _):
    bucket = event["bucket"]
    prefix = event["prefix"]  # e.g., "trading_docs/"
    texts, meta = [], []

    objs = s3.list_objects_v2(Bucket=bucket, Prefix=prefix).get("Contents", [])
    for o in objs:
        if not o["Key"].lower().endswith(".pdf"): continue
        b = s3.get_object(Bucket=bucket, Key=o["Key"])["Body"].read()
        for c in chunk(read_pdf_bytes(b)):
            texts.append(c)
            meta.append({"source": o["Key"]})

    X = embed(texts)
    index = faiss.IndexFlatIP(X.shape[1])
    faiss.normalize_L2(X)
    index.add(X)

    faiss.write_index(index, INDEX_PATH)
    json.dump(meta, open(META_PATH,"w"))
    return {"chunks": len(texts)}
