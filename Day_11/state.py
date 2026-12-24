
#! return the dict with all necassary details that will have idea will the user request have been acchived
def create_state(user_request,max_step=5):
    return {
        "user_request": user_request,
        "tasks": [],
        "current_task": None,
        "current_step": 0,
        "max_step": max_step,
        "actions": [],
        "observation": [],
        "results": [],
        "memories": [],
        "finished": False,
        "final_answer": ""
    }


#! add to the memory for the the current execution data sotre 
def add_memory(state, memory):
    state["memories"].append(memory)

#! add the task in state
def add_task(state,task):
    state["tasks"].append(
        {
            "task":task,
            "status":"pending"
        }
    )



def complete_task(state, task):

    # Normalize the task received from the planner.
    # This makes the comparison tolerant of:
    # "Generate password"
    # "generate password"
    # "generate_password"

    normalized_task = (
        task
        .strip()
        .lower()
        .replace("_", " ")
    )

    for item in state["tasks"]:

        normalized_existing_task = (
            item["task"]
            .strip()
            .lower()
            .replace("_", " ")
        )

        if normalized_existing_task == normalized_task:

            item["status"] = "completed"

            return True

    return False





#! append the action
def add_action(state,action):
    state["actions"].append(action)



#! record the observation of the step that help tp get what step is preformed
def record_observation(state,action,observation):
    state["observation"].append(
        {
            "step":state["current_step"],
            "action":action,
            "observation":observation
        }
    )


#* increase the step after each succesfull execution
def next_step(state):
    state["current_step"]+=1


#* add the result state 
def add_result(state, result):

    state["results"].append(result)


#! check whether it need to continue
def can_continue(state):
    return(
        not state["finished"] and state["current_step"] < state["max_step"]
    )


#! update the finish in state dict
def finish(state,answer):
    state["final_answer"]=answer
    state["finished"]=True



#* give the list all pending task 
def get_pending_tasks(state):

    return [
        item["task"]
        for item in state["tasks"]
        if item["status"] == "pending"
    ]



#! check whether all task is completed or not
def all_tasks_completed(state):

    if not state["tasks"]:
        return False

    return all(
        item["status"] == "completed"
        for item in state["tasks"]
    )
