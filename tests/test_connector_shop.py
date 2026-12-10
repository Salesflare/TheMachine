"""Shop MCP tests never touch the network."""
import json
import time
import unittest
from urllib.parse import parse_qs
from unittest.mock import patch

import onboarding
from connectors import shop


class ShopConnector(unittest.TestCase):
    def test_expired_token_never_leaves_with_anonymous_calls(self):
        client = shop.Client({'access_token': 'expired_fixture', 'scope': 'personal_agent', 'expires_at': time.time() - 1})
        with patch.object(shop, 'request', return_value=(200, {'result': {'structuredContent': {}}})) as request:
            self.assertEqual(client.call('search_catalog', {'catalog': {'query': 'coffee'}}), {})
            self.assertNotIn('Authorization', request.call_args.args[3])
            with self.assertRaises(shop.ShopError):
                client.call('search_orders', {})
            with self.assertRaises(ValueError):
                client.call('complete_checkout', {})
            request.assert_called_once()

    def test_revoked_token_can_only_retry_optional_tools_without_it(self):
        client = shop.Client({'access_token': 'revoked_fixture', 'scope': 'personal_agent', 'expires_at': time.time() + 60})
        with patch.object(shop, 'request', side_effect=[(401, {}), (200, {'result': {'structuredContent': {}}})]) as request:
            client.call('lookup_catalog', {})
            self.assertIn('Authorization', request.call_args_list[0].args[3])
            self.assertNotIn('Authorization', request.call_args_list[1].args[3])

    def test_only_the_local_opt_in_offers_shop(self):
        for config in ({}, {'shop_signin': False}, {'shop_signin': True, 'manage_url': 'https://hosted.example/'}):
            self.assertIsNone(shop.client_id(config))
            self.assertNotIn('shop', [s['name'] for s in onboarding.catalog(config)])
        [source] = [s for s in onboarding.catalog({'shop_signin': True}) if s['name'] == 'shop']
        self.assertEqual(source['label'], 'Shop')
        self.assertEqual(source['form']['button'], 'Sign in with Shop')
        self.assertFalse(source['form']['scope'])
        self.assertEqual(shop.client_id({'shop_signin': True}), shop.CLI_CLIENT)
        self.assertEqual(shop.client_id({'shop_signin': True, 'shop_client_id': 'test-client'}), 'test-client')

    def test_device_flow_obeys_slow_down_and_only_exposes_the_user_code(self):
        replies = [(200, {'device_code': 'private_device_fixture', 'user_code': 'CODE-234',
                          'verification_uri': 'https://accounts.shop.app/device', 'interval': 1, 'expires_in': 70}),
                   (400, {'error': 'slow_down'}),
                   (200, {'access_token': 'private_token_fixture', 'expires_in': 60}),
                   (200, {'result': {'structuredContent': {'buyer': {'email': 'shopper@example.test'}}}})]
        seen = []

        def show(code=False):
            if code is not False:
                seen.append(code)
            return True

        with patch.object(shop, 'request', side_effect=replies) as request, patch.object(shop.time, 'sleep') as sleep:
            email, grant = shop.device_signin({'shop_signin': True, 'shop_client_id': 'test-client'}, show)
        self.assertEqual((email, grant['scope']), ('shopper@example.test', 'openid email personal_agent'))
        self.assertEqual(sleep.call_count, 7)
        self.assertEqual(seen, [{'kind': 'shop', 'app': 'Shop', 'code': 'CODE-234', 'url': 'https://accounts.shop.app/device'}, None])
        start, first, second, account = (c.args for c in request.call_args_list)
        self.assertEqual(start[:2], ('accounts.shop.app', '/oauth/device'))
        self.assertEqual(parse_qs(start[2])['resource'], [shop.MCP])
        self.assertEqual(parse_qs(start[2])['client_id'], ['test-client'])
        self.assertEqual(first, second)
        self.assertEqual(account[3]['Authorization'], 'Bearer private_token_fixture')
        self.assertEqual(json.loads(account[2])['params']['name'], 'get_account')


if __name__ == '__main__':
    unittest.main()
