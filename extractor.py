    async def _perform_update(self) -> None:
        if self._ongoing_update.locked():
            return

        async with self._ongoing_update:
            logger.info('update started')
            self._extraction_done.clear()
            browser = await nodriver.start(
                headless=False,
                browser_args=[
                    '--no-sandbox',
                    '--disable-setuid-sandbox',
                    '--disable-dev-shm-usage',
                    '--disable-gpu',
                    '--mute-audio'
                ],
                browser_executable_path=self.browser_path,
                user_data_dir=self.profile_path
            )
            tab = browser.main_tab
            tab.add_handler(nodriver.cdp.network.RequestWillBeSent, self._send_handler)
            await tab.get('https://youtube.com')
            await self._wait_for_handler()
            await tab.close()
            browser.stop()
