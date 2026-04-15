// Mock the stripe module before requiring the checkout file
const mockCreate = jest.fn();
jest.mock('stripe', () => {
    return jest.fn().mockImplementation(() => ({
        checkout: {
            sessions: {
                create: mockCreate
            }
        }
    }));
});

const checkout = require('../api/checkout');

describe('api/checkout.js', () => {
    let req, res;

    beforeEach(() => {
        // Reset environment variables
        process.env.STRIPE_SECRET_KEY = 'test_secret_key';

        req = {
            method: 'POST',
            body: {
                tier: 'monthly'
            }
        };

        res = {
            status: jest.fn().mockReturnThis(),
            json: jest.fn(),
            send: jest.fn()
        };
    });

    afterEach(() => {
        jest.clearAllMocks();
    });

    it('should create a checkout session successfully', async () => {
        mockCreate.mockResolvedValue({
            id: 'test_session_id'
        });

        await checkout(req, res);

        expect(mockCreate).toHaveBeenCalledWith(expect.objectContaining({
            payment_method_types: ['card'],
            mode: 'subscription',
        }));
        expect(res.status).toHaveBeenCalledWith(200);
        expect(res.json).toHaveBeenCalledWith({ sessionId: 'test_session_id' });
    });

    it('should return 500 when stripe.checkout.sessions.create throws an error', async () => {
        const errorMessage = 'Stripe API error';
        mockCreate.mockRejectedValue(new Error(errorMessage));

        await checkout(req, res);

        expect(mockCreate).toHaveBeenCalled();
        expect(res.status).toHaveBeenCalledWith(500);
        expect(res.json).toHaveBeenCalledWith({ error: errorMessage });
    });

    it('should return 405 for non-POST methods', async () => {
        req.method = 'GET';

        await checkout(req, res);

        expect(res.status).toHaveBeenCalledWith(405);
        expect(res.send).toHaveBeenCalledWith('Method Not Allowed');
    });

    it('should return 500 if STRIPE_SECRET_KEY is not configured', async () => {
        delete process.env.STRIPE_SECRET_KEY;

        await checkout(req, res);

        expect(res.status).toHaveBeenCalledWith(500);
        expect(res.json).toHaveBeenCalledWith({ error: 'Stripe Secret Key not configured in Vercel Environment Variables.' });
    });
});
