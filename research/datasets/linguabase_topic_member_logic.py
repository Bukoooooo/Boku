"""Pure structural checks for Linguabase topic member-count consistency."""
def classify_topic_members(member_count,members):
    if not isinstance(members,list):
        return {"classification":"members_not_list","member_count":member_count,
                "parsed_member_count":None,"review_required":True}
    if any(not isinstance(x,str) or not x.strip() for x in members):
        return {"classification":"invalid_member_value","member_count":member_count,
                "parsed_member_count":len(members),"review_required":True}
    if not isinstance(member_count,int) or isinstance(member_count,bool):
        return {"classification":"member_count_missing_or_invalid","member_count":member_count,
                "parsed_member_count":len(members),"review_required":True}
    if member_count!=len(members):
        return {"classification":"member_count_mismatch","member_count":member_count,
                "parsed_member_count":len(members),"review_required":True}
    return {"classification":"valid","member_count":member_count,
            "parsed_member_count":len(members),"review_required":False}
