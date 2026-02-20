import httpx


async def discover_and_call_diet_agent():
    """ANP flow: Discover -> Auth -> Call."""

    async with httpx.AsyncClient(timeout=10.0) as client:
        adp_resp = await client.get("http://localhost:8002/.well-known/ad.json")
        adp_resp.raise_for_status()
        adp = adp_resp.json()

        print(f"Discovered: {adp['name']} DID: {adp['did']}")
        print(f"Authenticating via DID: {adp['did']}")

        rpc_url = adp["interfaces"][0]["url"]

        resp = await client.post(
            rpc_url,
            json={
                "jsonrpc": "2.0",
                "id": 1,
                "method": "get_diet_plan",
                "params": {"weight": 80},
            },
        )
        resp.raise_for_status()
        result = resp.json()

        print(f"Diet Plan: {result['result']}")
        return result


if __name__ == "__main__":
    import asyncio

    asyncio.run(discover_and_call_diet_agent())
