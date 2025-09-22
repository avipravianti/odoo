/** @odoo-module */
import { patch } from "@web/core/utils/patch";
import { TicketScreen } from "@point_of_sale/app/screens/ticket_screen/ticket_screen";

patch(TicketScreen.prototype, {
    /**
     * Set maximum refund quantity for all orderlines in the selected order
     * This function directly accesses the selected order and its lines
     */
    setMaxRefundQuantity() {
        // Get the selected order directly from the component
        const order = this.getSelectedOrder();
        if (!order) {
            console.warn("No order selected for refund");
            return;
        }

        console.log("Setting max quantity for order:", order.name);

        // Get all orderlines from the selected order
        const orderlines = order.get_orderlines();
        if (!orderlines.length) {
            console.warn("No orderlines found in the order");
            return;
        }

        // Make sure lineToRefund is initialized
        if (!order.uiState.lineToRefund) {
            order.uiState.lineToRefund = {};
        }

        // For each orderline, set the refund quantity to the maximum available
        for (const line of orderlines) {
            // Skip if the line is already fully refunded
            const refundedQty = line.refunded_qty || 0;
            const originalQty = line.qty;
            const maxRefundableQty = originalQty - refundedQty;

            // Skip if nothing to refund
            if (maxRefundableQty <= 0) continue;

            // Set maximum refundable quantity
            order.uiState.lineToRefund[line.uuid] = {
                qty: maxRefundableQty,
                line: line,
                maxQty: maxRefundableQty,
            };

            console.log(`Set refund qty for ${line.product_id.name}: ${maxRefundableQty}`);
        }

        this.render(true);
    },
});
