const stripe = require('stripe')(process.env.STRIPE_SECRET_KEY);

module.exports = async (req, res) => {
    if (req.method !== 'POST') return res.status(405).send('Method Not Allowed');

    const { tier } = req.body;
    
    // Tier Mapping
    const configs = {
        monthly: {
            name: 'Sovereign Pro - Monthly',
            price: process.env.STRIPE_PRICE_MONTHLY || 'price_monthly_placeholder',
            mode: 'subscription'
        },
        lifetime: {
            name: 'Sovereign Master - Lifetime Institutional',
            price: process.env.STRIPE_PRICE_LIFETIME || 'price_lifetime_placeholder',
            mode: 'payment'
        }
    };

    if (!process.env.STRIPE_SECRET_KEY || process.env.STRIPE_SECRET_KEY === 'your_stripe_secret_key_here') {
        return res.status(500).json({ error: 'Stripe Secret Key not configured in Vercel Environment Variables.' });
    }

    const config = configs[tier] || configs.lifetime;

    try {
        const session = await stripe.checkout.sessions.create({
            payment_method_types: ['card'],
            line_items: [{
                price: config.price,
                quantity: 1,
            }],
            mode: config.mode,
            success_url: `${process.env.VERCEL_URL || 'http://localhost:3000'}/api/verify?session_id={CHECKOUT_SESSION_ID}`,
            cancel_url: `${process.env.VERCEL_URL || 'http://localhost:3000'}/`,
        });

        res.status(200).json({ sessionId: session.id });
    } catch (err) {
        res.status(500).json({ error: err.message });
    }
}
