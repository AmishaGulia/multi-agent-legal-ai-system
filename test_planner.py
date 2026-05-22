from app.agents.planner_agent import planner_agent

while True:
    query = input("\nEnter legal query: ")

    if query.lower() == "exit":
        break

    state = {
        "query": query
    }

    result = planner_agent(state)

    print("\nGenerated Tasks:")
    for task in result["tasks"]:
        if task.strip():
            print("-", task)