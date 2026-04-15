// We don't need to actually call Stripe since the method check happens first,
// but we might need to mock environment variables so the require doesn't fail
// if it tries to init stripe without a key.
process.env.STRIPE_SECRET_KEY = 'test_key';

const checkoutHandler = require('./checkout');

describe('Checkout API Handler', () => {
  it('should return 405 Method Not Allowed if the request method is not POST', async () => {
    // Arrange
    const req = {
      method: 'GET', // or anything other than POST
      body: {}
    };

    const res = {
      status: jest.fn().mockReturnThis(), // allow chaining res.status().send()
      send: jest.fn(),
      json: jest.fn()
    };

    // Act
    await checkoutHandler(req, res);

    // Assert
    expect(res.status).toHaveBeenCalledWith(405);
    expect(res.send).toHaveBeenCalledWith('Method Not Allowed');
  });
});
