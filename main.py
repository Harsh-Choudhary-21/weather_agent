from agents.supervisor import Supervisor


def main() -> None:
    supervisor = Supervisor()
    user_request = (
        "Assess weather prediction markets for rain probability and recommend a paper trade "
        "for the supported cities."
    )
    result = supervisor.handle_request(user_request)

    print("=== Weather Prediction Market Recommendation ===")
    print(result)


if __name__ == "__main__":
    main()
