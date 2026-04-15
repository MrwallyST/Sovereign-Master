const mockRetrieve = jest.fn();
jest.mock('stripe', () => {
    return jest.fn().mockImplementation(() => ({
        checkout: {
            sessions: {
                retrieve: mockRetrieve
            }
        }
    }));
});

const verify = require('./verify');

describe('API Verify Module', () => {
    let req;
    let res;

    beforeEach(() => {
        req = {
            query: {}
        };
        res = {
            status: jest.fn().mockReturnThis(),
            send: jest.fn(),
            redirect: jest.fn(),
            json: jest.fn()
        };
        jest.clearAllMocks();
        mockRetrieve.mockReset();
    });

    test('should return 400 if session_id is missing', async () => {
        await verify(req, res);
        expect(res.status).toHaveBeenCalledWith(400);
        expect(res.send).toHaveBeenCalledWith('Session ID required');
    });

    test('should redirect to success page on paid status (monthly)', async () => {
        req.query.session_id = 'sess_123';
        process.env.STRIPE_PRICE_MONTHLY = 'price_monthly';
        process.env.VERCEL_URL = 'example.com';

        mockRetrieve.mockResolvedValue({
            payment_status: 'paid',
            line_items: {
                data: [
                    { price: { id: 'price_monthly' } }
                ]
            }
        });

        await verify(req, res);

        expect(mockRetrieve).toHaveBeenCalledWith('sess_123', { expand: ['line_items'] });
        expect(res.redirect).toHaveBeenCalled();
        const redirectUrl = res.redirect.mock.calls[0][0];
        expect(redirectUrl).toMatch(/^https:\/\/example\.com\/success\.html\?license=SOV-MON-([A-Z0-9]{4})-([A-Z0-9]{4})-\d$/);
    });

    test('should redirect to success page on paid status (lifetime)', async () => {
        req.query.session_id = 'sess_123';
        process.env.STRIPE_PRICE_MONTHLY = 'price_monthly';
        process.env.VERCEL_URL = 'example.com';

        mockRetrieve.mockResolvedValue({
            payment_status: 'paid',
            line_items: {
                data: [
                    { price: { id: 'price_lifetime' } }
                ]
            }
        });

        await verify(req, res);

        expect(mockRetrieve).toHaveBeenCalledWith('sess_123', { expand: ['line_items'] });
        expect(res.redirect).toHaveBeenCalled();
        const redirectUrl = res.redirect.mock.calls[0][0];
        expect(redirectUrl).toMatch(/^https:\/\/example\.com\/success\.html\?license=SOV-LIF-([A-Z0-9]{4})-([A-Z0-9]{4})-\d$/);
    });

    test('should return 403 on unpaid status', async () => {
        req.query.session_id = 'sess_456';
        mockRetrieve.mockResolvedValue({
            payment_status: 'unpaid'
        });

        await verify(req, res);

        expect(mockRetrieve).toHaveBeenCalledWith('sess_456', { expand: ['line_items'] });
        expect(res.status).toHaveBeenCalledWith(403);
        expect(res.send).toHaveBeenCalledWith('Payment not verified');
    });

    test('should return 500 on Stripe API error', async () => {
        req.query.session_id = 'sess_789';

        // Suppress console.error for this test
        const consoleSpy = jest.spyOn(console, 'error').mockImplementation(() => {});

        mockRetrieve.mockRejectedValue(new Error('Stripe API failed'));

        await verify(req, res);

        expect(res.status).toHaveBeenCalledWith(500);
        expect(res.send).toHaveBeenCalledWith('Internal Server Error');

        consoleSpy.mockRestore();
    });
});
