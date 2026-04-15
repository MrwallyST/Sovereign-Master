const test = require('node:test');
const assert = require('node:assert');
const verifyHandler = require('./verify');

test('verify.js Handler tests', async (t) => {

    await t.test('Should return 400 if session_id is missing', async () => {
        const req = { query: {} };
        let statusSet = 0;
        let bodySent = '';
        const res = {
            status: (code) => {
                statusSet = code;
                return res;
            },
            send: (body) => {
                bodySent = body;
            }
        };

        await verifyHandler(req, res);

        assert.strictEqual(statusSet, 400);
        assert.strictEqual(bodySent, 'Session ID required');
    });

    await t.test('Should return 403 if payment_status is unpaid', async () => {
        const req = { query: { session_id: 'cs_test_unpaid' } };
        let statusSet = 0;
        let bodySent = '';
        const res = {
            status: (code) => {
                statusSet = code;
                return res;
            },
            send: (body) => {
                bodySent = body;
            }
        };

        const mockStripe = {
            checkout: {
                sessions: {
                    retrieve: async (sessionId, options) => {
                        return {
                            id: sessionId,
                            payment_status: 'unpaid'
                        };
                    }
                }
            }
        };

        await verifyHandler(req, res, mockStripe);

        assert.strictEqual(statusSet, 403);
        assert.strictEqual(bodySent, 'Payment not verified');
    });

    await t.test('Should redirect if payment_status is paid', async () => {
        const req = { query: { session_id: 'cs_test_paid' } };
        let redirectUrl = '';
        const res = {
            redirect: (url) => {
                redirectUrl = url;
            }
        };

        const mockStripe = {
            checkout: {
                sessions: {
                    retrieve: async (sessionId, options) => {
                        return {
                            id: sessionId,
                            payment_status: 'paid',
                            line_items: {
                                data: [
                                    {
                                        price: {
                                            id: 'price_monthly_placeholder'
                                        }
                                    }
                                ]
                            }
                        };
                    }
                }
            }
        };

        // Temporarily clear console.error just in case
        const originalError = console.error;
        console.error = () => {};

        await verifyHandler(req, res, mockStripe);

        console.error = originalError;

        assert.ok(redirectUrl.includes('success.html?license=SOV-MON-'));
    });

    await t.test('Should return 500 on Stripe API failure', async () => {
        const req = { query: { session_id: 'cs_test_fail' } };
        let statusSet = 0;
        let bodySent = '';
        const res = {
            status: (code) => {
                statusSet = code;
                return res;
            },
            send: (body) => {
                bodySent = body;
            }
        };

        const mockStripe = {
            checkout: {
                sessions: {
                    retrieve: async (sessionId, options) => {
                        throw new Error('Stripe Network Error');
                    }
                }
            }
        };

        const originalError = console.error;
        console.error = () => {};

        await verifyHandler(req, res, mockStripe);

        console.error = originalError;

        assert.strictEqual(statusSet, 500);
        assert.strictEqual(bodySent, 'Internal Server Error');
    });
});
