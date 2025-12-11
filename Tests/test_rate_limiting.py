import unittest
from ganymede_marketplace import app, redis_client
from redis import Redis
from flask_limiter import Limiter


class RateLimitTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        self.app = app.test_client()
        redis_client.flushdb()

    def tearDown(self):
        redis_client.flushdb()
        pass

    def test_no_limit_hit(self):
        response = self.app.get('http://127.0.0.1:5000/login') 
        self.assertEqual(response.status_code, 200)

    def test_rate_limit_hit(self):
        for _ in range(11): 
            response = self.app.get('http://127.0.0.1:5000/login')
        self.assertEqual(response.status_code, 429)



if __name__ == "__main__":
    unittest.main()