const stripe = require('stripe');
const checkout = require('./checkout');

jest.mock('stripe', () => {
    const mockStripe = {
        checkout: {
            sessions: {
                create: jest.fn()
            }
        }
    };
    return jest.fn(() => mockStripe);
});

describe('Checkout API', () => {
    let req;
    let res;
    let stripeInstance;

    beforeEach(() => {
        req = {
            method: 'POST',
            body: { tier: 'monthly' }
        };
        res = {
            status: jest.fn().mockReturnThis(),
            json: jest.fn(),
            send: jest.fn()
        };

        process.env.STRIPE_SECRET_KEY = 'test_key';
        stripeInstance = stripe('test_key');

        jest.clearAllMocks();
    });

    it('should return 500 when session creation fails', async () => {
        // Mock session creation error
        const errorMessage = 'Stripe API Error';
        stripeInstance.checkout.sessions.create.mockRejectedValue(new Error(errorMessage));

        await checkout(req, res);

        expect(stripeInstance.checkout.sessions.create).toHaveBeenCalled();
        expect(res.status).toHaveBeenCalledWith(500);
        expect(res.json).toHaveBeenCalledWith({ error: errorMessage });
    });
});
