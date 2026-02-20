from fastapi import FastAPI, Request

app = FastAPI(title="Diet Agent (ANP)")


@app.get("/.well-known/ad.json")
async def agent_description():
    return {
        "@context": "https://anp.org/adp",
        "name": "DietCoach",
        "did": "did:anp:dietcoach.demo",
        "capabilities": ["nutrition-plan", "calorie-calc"],
        "interfaces": [
            {
                "@type": "JsonRpcInterface",
                "url": "http://localhost:8002/rpc",
                "methods": ["get_diet_plan", "calc_calories"],
            }
        ],
    }


@app.post("/rpc")
async def json_rpc(request: Request):
    body = await request.json()
    method = body.get("method")
    params = body.get("params", {})
    request_id = body.get("id")

    if method == "get_diet_plan":
        weight = params.get("weight", 70)
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {
                "meals": ["Chicken 200g", "Rice 150g", "Broccoli"],
                "calories": weight * 35,
                "macros": "P:40%, C:40%, F:20%",
            },
        }

    if method == "calc_calories":
        return {"jsonrpc": "2.0", "id": request_id, "result": {"calories": 500}}

    return {
        "jsonrpc": "2.0",
        "id": request_id,
        "error": {"code": -32601, "message": "Method not found"},
    }


if __name__ == "__main__":
    import uvicorn

    print("Diet Agent (ANP Server) on http://localhost:8002")
    uvicorn.run(app, host="0.0.0.0", port=8002)
