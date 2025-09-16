frappe.ui.form.on("Sales Invoice Item", {
    // This event sets a custom query for the 'item_code' Link field.
    item_code: function(frm, cdt, cdn) {
        // Return a dictionary with 'filters' to restrict the options.
        frm.fields_dict["items"].grid.get_field("item_code").get_query = function(doc, cdt, cdn) {
            return {
                "filters": {
                    "is_active": 1 // This filters the list to show only items where the 'is_active' checkbox is checked.
                }
            };
        };
    }
});