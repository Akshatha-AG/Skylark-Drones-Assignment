import requests

API_KEY = "API_Key"
WORK_ORDERS_BOARD_ID = "5026569413"

def fetch_board_data(board_id):
    url = "https://api.monday.com/v2"

    query = f"""
    query {{
      boards(ids: {board_id}) {{
        name
        items_page {{
          items {{
            name
            column_values {{
              text
              column {{
                title
              }}
            }}
          }}
        }}
      }}
    }}
    """

    response = requests.post(
        url,
        json={"query": query},
        headers={"Authorization": API_KEY}
    )

    return response.json()


def parse_board_data(data):
    items = data["data"]["boards"][0]["items_page"]["items"]
    
    parsed = []

    for item in items:
        row = {"name": item["name"]}
        for col in item["column_values"]:
            title = col["column"]["title"]
            value = col["text"]
            row[title] = value
        parsed.append(row)

    return parsed


def count_items(data):
    return len(data)


def filter_by_keyword(data, keyword):
    results = []
    for row in data:
        for value in row.values():
            if value and keyword.lower() in str(value).lower():
                results.append(row)
                break
    return results


# Fetch data from boards
deals_data = fetch_board_data(DEALS_BOARD_ID)
work_orders_data = fetch_board_data(WORK_ORDERS_BOARD_ID)

# Parse data
deals_parsed = parse_board_data(deals_data)
work_orders_parsed = parse_board_data(work_orders_data)


print("\nMonday Business Intelligence Agent Ready")
print("----------------------------------------")

while True:
    question = input("\nAsk a question (type 'exit' to quit): ").lower()

    if question == "exit":
        break

    elif "deals" in question:
        print("Total Deals:", count_items(deals_parsed))

    elif "work orders" in question:
        print("Total Work Orders:", count_items(work_orders_parsed))

    elif "sector" in question:
        keyword = input("Enter sector name: ")
        results = filter_by_keyword(deals_parsed, keyword)
        print(f"There are {len(results)} deals in the {keyword} sector.")

    elif "summary" in question or "report" in question:
        print("\nLeadership Update")
        print("------------------")
        print("Total Deals:", count_items(deals_parsed))
        print("Total Work Orders:", count_items(work_orders_parsed))
        print("Pipeline and execution data reviewed successfully.")

    else:
        print("Sorry, I didn't understand that question.")