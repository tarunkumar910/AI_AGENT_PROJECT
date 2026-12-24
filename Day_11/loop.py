#* Import all function from the state agent that will help to excute the more then one action
from state import (  create_state,
    add_task,
    add_action,
    record_observation,
    add_result,
    complete_task,
    all_tasks_completed,
    next_step,
    can_continue,
    add_memory,
    finish)

from task_planner import decompose_task

from memory import save_memory,save_semantic_memory, search_semantic_memories

from memory_extractor import extract_memory

#! we need to parse the decision that will not create any problem to me 
def parse_decision(decision):
    task=None
    tool= None
 
    # Handle the normal two-line format
    for line in decision.splitlines():
        line=line.strip()
        

        if line.startswith("TASK:"):
            task=line[5:].strip()

        elif line.startswith("TOOL:"):
            tool=line[5:].strip()



    # handle the case where the LLM puts
    # TASK and TOOL on the same line.

    if task and "TOOL:" in task:
        parts=task.split("TOOL:",1)
        task=parts[0].strip()

        if not tool:
            tool=parts[1].strip()



    return task, tool











#* this function will combine the planner, state agent, mcp client and user reruest and execute until get the final answer
async def run_agent_loop(
        user_request,
        planner,
        execute_action,
        format_anwer,
        tools,
        client
):

    state= create_state(user_request) #! create the state agent

    #! it will fetch if any such conversion had happend previosly reduce the excution timr
    memories = search_semantic_memories(
    user_request,
    top_k=3
    ) 

    for memory in memories:
        add_memory(state,memory)



    
    # --------------------------------
    #* Step 1: Decompose the goal
    # --------------------------------
    planned_tasks=decompose_task(user_request)

    for task in planned_tasks:
        add_task(state,task)

   



    # --------------------------------
    #* Step 2: Autonomous loop
    # --------------------------------
    

    #* this is the heart of our agent (it will excute the multiple action accourding the user request)
    while can_continue(state):

        # --------------------------------
        #* Check whether all tasks are done
        # --------------------------------


        if all_tasks_completed(state):

            answer=format_anwer(state)

            finish(state,answer)

            break

        




        #* the planner will decide what to do next
        decision=planner(state,tools)
       # print("Planner selected ", decision)




        
        #! check FINISH or not
        if decision.strip().upper() == "FINISH":
            answer=format_anwer(state)

            finish(state,answer)



            save_memory(user_request,answer)

            #! check the answer that is important and is there any point to save it 
            fact=extract_memory(user_request,answer)
            if fact != "NONE":
                save_semantic_memory(fact)

            break




        # --------------------------------
        #* Extract task and tool
        # -------------------   -------------

        #! basically seprate the tool and task name from the decision 
        task, tool = parse_decision(
            decision
        )

        if not task or not tool:

            add_result(
                state,
                "Invalid planner decision."
            )

            next_step(state)

            continue



        state["current_task"] = task




        #! execute the action executor
        observation= await execute_action(tool,client)


        # --------------------------------
        #* Update state
        # --------------------------------       

        # execute the add action from the state
        add_action(state,decision)

        # execute the observation that will help what had happened from the state
        record_observation(
            state,
            decision,observation
        )
        add_result(
            state,
            observation
        )



        # --------------------------------
        # Mark task complete
        # --------------------------------

        if not observation.lower().startswith(
            "error"
        ):

            complete_task(
                state,
                task
            )

        
        else:

            add_result(
                state,
                "The previous action failed. "
                "The planner must reconsider."
            )


            
        # now get to the next iteration from the state
        next_step(state)

    return state

    