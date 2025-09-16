# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import frappe
from frappe.model.document import Document

class SalesInvoice(Document):
    def validate(self):
        self.calculate_totals()
        self.validate_stock()

    def on_submit(self):
        self.update_stock()

    def calculate_totals(self):
        grand_total = 0
        for item_row in self.items:
            # Fetch the price from the Item Details DocType.
            item_doc = frappe.get_doc("Item Details", item_row.item_code)
            
            # Set the item price if it's not already defined.
            if not item_row.price:
                item_row.price = item_doc.price

            # Calculate the amount for each item.
            item_row.amount = item_row.price * item_row.quantity
            grand_total += item_row.amount
        
        self.grand_total = grand_total

    def validate_stock(self):
        for item_row in self.items:
            item_doc = frappe.get_doc("Item Details", item_row.item_code)
            
            if item_row.quantity > item_doc.stock_quantity:
                frappe.throw(
                    f"Insufficient stock for {item_doc.item_name}. Only {item_doc.stock_quantity} units available."
                )

    def update_stock(self):
        for item_row in self.items:
            item_doc = frappe.get_doc("Item Details", item_row.item_code)
            
            new_stock_qty = item_doc.stock_quantity - item_row.quantity
            
            frappe.db.set_value(
                "Item Details", item_doc.name, "stock_quantity", new_stock_qty
            )
            frappe.msgprint(f"Stock for {item_doc.item_name} updated. New stock: {new_stock_qty}.")