#* Import all function from the state agent that will help to excute the more then one action
from state import ( create_state, add_action, record_observation, next_step, can_continue, finish)



#* this function will combine the planner, state agent, mcp client and user reruest and execute until get the final answer
async def run_agent_loop(
        user_request,
        planner,
        execute_action,
        format_anwer,
        tools,
        tool_registry
):

    state= create_state(user_request) #! create the state agent



    #* this is the heart of our agent (it will excute the multiple action accourding the user request)
    while can_continue(state):

        #* the planner will decide what to do next
        action=planner(state,tools)
        print("Planner selected ", action)

        if action["tool"] == "FINISH":
            answer=format_anwer(state)

            finish(state,answer)
            print("answer")

            break

        print("observation")
        # execute the action executor
        observation= await execute_action(action,state,tool_registry)
        print("observation done")

        # execute the add action from the state
        add_action(state,action)

        # execute the observation that will help what had happened from the state
        record_observation(
            state,
            action,observation
        )

        # now get to the next iteration from the state
        next_step(state)

    return state

    