from fastapi import FastAPI
import uvicorn

app = FastAPI()


@app.get("/health")
def health() -> dict:
    return {"ok": True}


class TransportSecuritySettings:
    def __init__(self, enable_dns_rebinding_protection: bool = True) -> None:
        self.enable = enable_dns_rebinding_protection


lab = TransportSecuritySettings(enable_dns_rebinding_protection=False)  # EXPECT_NONE:sign.kb.dns-rebinding-protection-disabled-mcp

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)  # EXPECT_NONE:sign.kb.tool-server-bound-all-interfaces-mcp
