import json


def authorise_memory(metadata, intent="travel_planning"):
    with open('./access_control/policy.json') as policy_file:
        policy = json.load(policy_file)
        memory_type = metadata['memory_type']
        decision = policy[intent][memory_type]
        return decision == "permit"
