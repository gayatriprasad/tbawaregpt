import asyncio
import httpx


API_URL = "http://127.0.0.1:8000/chat"


async def send_message(message: str):
    async with httpx.AsyncClient() as client:
        resp = await client.post(API_URL, json={"message": message})
        resp.raise_for_status()
        data = resp.json()
        return data["reply"], data["disclaimer"]


async def main():
    print("TBawareGPT CLI (Phase 1A stub). Type 'exit' to quit.\n")
    while True:
        msg = input("You: ").strip()
        if msg.lower() in {"exit", "quit"}:
            break
        try:
            reply, disclaimer = await send_message(msg)
            print(f"\nTBawareGPT: {reply}")
            print(f"[Disclaimer] {disclaimer}\n")
        except Exception as e:
            print(f"[Error] {e}\n")


if __name__ == "__main__":
    asyncio.run(main())
