
#! return the dict with all necassary details that will have idea will the user request have been acchived
def create_state(user_request,max_step=5):
    return {
        "user_request": user_request,
        "current_step" : 0,
        "max_step":max_step,
        "actions":[],
        "observation":[],
        "finished":False,
        "final_answer":""
    }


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



#! check whether it need to continue
def can_continue(state):
    return(
        not state["finished"] and state["current_step"] < state["max_step"]
    )


#! update the finish in state dict
def finish(state,answer):
    state["final_answer"]=answer
    state["finished"]=True