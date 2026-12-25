# Patched SideStore build

Builds [SideStore](https://github.com/SideStore/SideStore) with these changes:

- `patches/em_proxy.patch`: rebind the EMProxy socket after iOS reclaims it. By cirolosapio, from [SideStore/em_proxy#5](https://github.com/SideStore/em_proxy/pull/5).
- `patches/minimuxer.patch`: retry device checks, profile installs and app uploads when the connection drops (`early eof`), and allow refreshing without Wi-Fi (experimental).

The upstream commits are pinned in `.github/workflows/build.yml`. The IPA is attached to the release. Unofficial build; upstream licenses apply.
