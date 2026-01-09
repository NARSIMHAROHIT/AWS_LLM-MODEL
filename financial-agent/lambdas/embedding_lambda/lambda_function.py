import os, json, boto3, faiss, numpy as np

brt = boto3.client("bedrock-runtime")
EFS = os.environ["EFS_PATH"]

index = faiss.read_index(f"{EFS}/faiss.index")
meta  = json.load(open(f"{EFS}/meta.json"))

def embed(q):
    r = brt.invoke_model(
        modelId=os.environ["EMBED_MODEL"],
        body=json.dumps({"inputText": q})
    )
    v = np.array([json.loads(r["body"].read())["embedding"]]).astype("float32")
    faiss.normalize_L2(v)
    return v

def lambda_handler(event, _):
    q = event.get("prompt","")
    D,I = index.search(embed(q), k=5)
    context = "\n\n".join(meta[i]["source"] for i in I[0])

    resp = brt.converse(
        modelId=os.environ["LLM_MODEL"],
        messages=[{"role":"user","content":[{"text":f"Context:\n{context}\n\nQ:{q}"}]}]
    )
    return {"statusCode":200,"body":json.dumps({
        "answer": resp["output"]["message"]["content"][0]["text"]
    })}
