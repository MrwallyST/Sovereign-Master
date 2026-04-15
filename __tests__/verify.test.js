const verify = require('../api/verify');

describe('verify API', () => {
    it('should return 400 if session_id is missing', async () => {
        const req = { query: {} };
        const res = {
            status: jest.fn().mockReturnThis(),
            send: jest.fn()
        };

        await verify(req, res);

        expect(res.status).toHaveBeenCalledWith(400);
        expect(res.send).toHaveBeenCalledWith('Session ID required');
    });
});
