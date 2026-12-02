"""Standalone single-edition isolation and SEO leak tests (gate edition)."""
from __future__ import annotations

import asyncio
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from fastapi import HTTPException

from astra_backend.editions import get_edition
from astra_backend.exchanges.registry import registered_venues
from astra_backend.routers import dashboard as dash_router
from astra_backend.routers import system as sys_router


class StandaloneEditionIsolationTests(unittest.TestCase):
    def _call_admin_about(self):
        with tempfile.TemporaryDirectory() as tmp:
            db_path = Path(tmp) / "gateway.db"
            with (
                mock.patch.object(sys_router, "require_admin_header"),
                mock.patch.object(sys_router, "refresh_settings"),
                mock.patch.object(sys_router, "read_pid", return_value=None),
                mock.patch.object(sys_router, "process_running", return_value=False),
                mock.patch.object(sys_router, "GATEWAY_DB_PATH", db_path),
                mock.patch.object(sys_router, "app_attr", side_effect=lambda name, default=None: default),
            ):
                return sys_router.admin_about(x_astra_admin_token="test", x_astra_session=None)

    def test_edition_isolation_across_api_and_seo(self):
        env_vars = {
            "ASTRA_EDITION": 'gate',
            "ASTRA_STRICT_PROMO_MODE": "0",
            "ASTRA_SITE_URL": "",
            "ASTRA_REPO_URL": "",
        }
        with mock.patch.dict(os.environ, env_vars):
            ed = get_edition()
            self.assertEqual(ed.venue, 'gate')
            self.assertEqual(registered_venues(), ['gate'])

            payload = sys_router.system_edition()
            self.assertEqual(payload["venue"], 'gate')
            self.assertEqual(payload["btc_symbol"], 'BTC_USDT')
            self.assertEqual(payload["symbol_suffix"], '_USDT')
            self.assertEqual(payload["site_url"], 'https://gate.astraquant.top')
            self.assertEqual(payload["repo_url"], 'https://github.com/0xethanq/astra-quant-gate')

            with mock.patch.object(sys_router, "refresh_settings"):
                refs = sys_router.referral_channels()
            channels = refs.get("channels", [])
            self.assertEqual(len(channels), 1)
            self.assertEqual(channels[0]["key"], 'gate')
            self.assertEqual(channels[0]["code"], 'MCHDBKYF')
            self.assertEqual(refs.get("partner_channels", []), [])

            about = self._call_admin_about()
            self.assertEqual(about["product"]["edition"], 'gate')
            self.assertIn('gate', about["channels"])
            for term in ('okx', 'binance'):
                self.assertNotIn(term, about["repository"]["url"].lower())
                self.assertNotIn(term, about["channels"])

            robots = asyncio.run(dash_router.robots_txt()).body.decode("utf-8")
            self.assertIn('https://gate.astraquant.top/sitemap.xml', robots)

            sitemap = asyncio.run(dash_router.sitemap_xml()).body.decode("utf-8")
            self.assertIn('https://gate.astraquant.top/', sitemap)

            llms = asyncio.run(dash_router.llms_txt()).body.decode("utf-8")
            self.assertIn('https://gate.astraquant.top/', llms)
            for term in ('okx', 'binance'):
                self.assertNotIn(term, llms.lower())

            self.assertTrue(ed.is_valid_symbol('BTC_USDT'))
            for bad_sym in ('BTC-USDT', 'BTC_USDT_PERP', 'USDT', 'BTCUSDT'):
                self.assertFalse(ed.is_valid_symbol(bad_sym))
                with self.assertRaises(HTTPException) as ctx:
                    dash_router.market_candles(bad_sym)
                self.assertEqual(ctx.exception.status_code, 400)

    def test_strict_promo_mode_strips_referrals_and_channels(self):
        with mock.patch.dict(os.environ, {"ASTRA_EDITION": 'gate', "ASTRA_STRICT_PROMO_MODE": "1"}):
            payload = sys_router.system_edition()
            self.assertTrue(payload["strict_promo_mode"])
            with mock.patch.object(sys_router, "refresh_settings"):
                refs = sys_router.referral_channels()
            self.assertEqual(refs.get("channels", []), [])
            self.assertEqual(refs.get("partner_channels", []), [])
            about = self._call_admin_about()
            self.assertEqual(about["channels"], {})


if __name__ == "__main__":
    unittest.main()
