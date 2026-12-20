import asyncio

from wepod import WepodClient


async def main():
    async with WepodClient(base_url="https://api.wepod.ir/") as z:
        await z.validate_username("09120000000")
        await z.authorize("09120000000")
        await z.verify(input("otp: "), username="09120000000")
        print(await z.landing.get_user_init_info())
        credit, cards, loans = await z.gather(
            z.wallet.get_account_credit(),
            z.digital_card.get_cards(),
            z.loan.get_contracts(),
        )
        print(credit, cards, loans)


if __name__ == "__main__":
    asyncio.run(main())
