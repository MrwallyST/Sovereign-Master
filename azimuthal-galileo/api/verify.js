const stripe = require('stripe')(process.env.STRIPE_SECRET_KEY);
const fs = require('fs');
const path = require('path');

module.exports = async (req, res) => {
    const { session_id } = req.query;

    if (!session_id) {
        return res.status(400).send('Session ID required');
    }

    try {
        const session = await stripe.checkout.sessions.retrieve(session_id, {
            expand: ['line_items']
        });

        if (session.payment_status === 'paid') {
            const lineItem = session.line_items.data[0];
            const isMonthly = lineItem.price.id === (process.env.STRIPE_PRICE_MONTHLY || 'price_monthly_placeholder');
            const prefix = isMonthly ? 'SOV-MON-' : 'SOV-LIF-';
            
            // Generate a random unique segment
            const random = Math.random().toString(36).substring(2, 6).toUpperCase() + 
                           '-' + 
                           Math.random().toString(36).substring(2, 6).toUpperCase() + 
                           '-' + 
                           Math.floor(Math.random() * 10); // Ends with a number as per algorithm

            const license = `${prefix}${random}`;

            // Redirect back to the journal with the license in the URL for auto-unlock
            const baseUrl = process.env.VERCEL_URL ? `https://${process.env.VERCEL_URL}` : 'http://localhost:3000';
            res.redirect(`${baseUrl}/journal?license=${license}`);
        } else {
            res.status(403).send('Payment not verified');
        }
    } catch (err) {
        console.error(err);
        res.status(500).send('Internal Server Error');
    }
};
