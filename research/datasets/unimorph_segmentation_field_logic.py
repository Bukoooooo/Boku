"""Pure structural classifier for UniMorph tab-separated segmentation rows."""

def classify_segmentation_fields(fields, expected_count=4):
    values=[str(x) for x in fields]
    empty_positions=[i+1 for i,value in enumerate(values) if not value.strip()]
    if len(values)==expected_count:
        return {"classification":"expected_field_count","field_count":len(values),
                "empty_field_positions":empty_positions,"safe_to_trim":False}
    if len(values)>expected_count:
        extras=values[expected_count:]
        if all(not value.strip() for value in extras):
            return {"classification":"extra_trailing_empty_fields","field_count":len(values),
                    "empty_field_positions":empty_positions,"safe_to_trim":True,
                    "extra_field_count":len(extras)}
        return {"classification":"extra_nonempty_fields","field_count":len(values),
                "empty_field_positions":empty_positions,"safe_to_trim":False,
                "extra_field_count":len(extras)}
    return {"classification":"missing_fields","field_count":len(values),
            "empty_field_positions":empty_positions,"safe_to_trim":False,
            "missing_field_count":expected_count-len(values)}
