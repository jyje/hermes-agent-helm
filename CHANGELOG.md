# Changelog

## 1.40.0

### Dependencies

- [#563](https://github.com/jyje/hermes-agent-helm/pull/563) [`e26f3d4`](https://github.com/jyje/hermes-agent-helm/commit/e26f3d43e7d788cf865de9d4525078800d0b372c) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v1.1.3.

## 1.39.0

### Dependencies

- [#559](https://github.com/jyje/hermes-agent-helm/pull/559) [`90792e7`](https://github.com/jyje/hermes-agent-helm/commit/90792e7eafe76c21aafd124b9815528ae3a18570) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v1.1.2.

### Documentation

- [#560](https://github.com/jyje/hermes-agent-helm/pull/560) [`1549683`](https://github.com/jyje/hermes-agent-helm/commit/15496830b45aba31f245da545ec2e4c9c7264602) - Documentation(dashboard): Fix 403 errors when saving changes in the dashboard

  Explain which setups return 403 on dashboard changes and sign-out since Hermes
  v1.1.0, and how to correct `dashboard.publicUrl` on new and existing volumes.

## 1.38.0

### Fixes

- [#554](https://github.com/jyje/hermes-agent-helm/pull/554) [`67d27da`](https://github.com/jyje/hermes-agent-helm/commit/67d27daf3e745508b46e1a5a966b660780d7791e) - Fix(openai): Use GPT-6 Luna as the default model and in the OpenAI examples

  Use `gpt-6-luna` instead of `gpt-4o-mini` as the chart default, in every OpenAI-backed example, the Argo CD examples, and the README command. OpenAI shuts `gpt-4o-mini` down on January 14, 2027. An existing `config.yaml` keeps the old model with `bootstrap.overwrite: false`, so follow the upgrade note before that date.

- [#556](https://github.com/jyje/hermes-agent-helm/pull/556) [`a2aa1fc`](https://github.com/jyje/hermes-agent-helm/commit/a2aa1fcd8ac7a27624c2749b2328e0f5fd5ff913) - Fix(anthropic): Use Claude Sonnet 5.6 in the Anthropic examples

  Use `claude-sonnet-5-6` instead of `claude-sonnet-4-6` in the Anthropic, Anthropic and Discord, and shared knowledge examples, and in the matching Argo CD examples. The price per token is lower. Sonnet 4.6 still works, and an existing release keeps its persisted model.

- [#555](https://github.com/jyje/hermes-agent-helm/pull/555) [`2ccdd0e`](https://github.com/jyje/hermes-agent-helm/commit/2ccdd0e52314958f04ad8ce15df3d98c1d59b322) - Fix(codex): Use GPT-6 Luna in the OpenAI Codex example

  Use `gpt-6-luna` instead of `gpt-5.6-terra` in the OpenAI Codex overlay. It is the model that this chart's live Codex checks ran. An existing release keeps its persisted model; the guide shows how to switch.

- [#556](https://github.com/jyje/hermes-agent-helm/pull/556) [`a2aa1fc`](https://github.com/jyje/hermes-agent-helm/commit/a2aa1fcd8ac7a27624c2749b2328e0f5fd5ff913) - Fix(deepinfra): Use DeepSeek V4.1 Flash in the DeepInfra example

  Use `deepseek-ai/DeepSeek-V4.1-Flash-1214` instead of `deepseek-ai/DeepSeek-V4-Flash` in the DeepInfra overlay. It is newer and costs slightly more; the guide lists both prices. An existing release keeps its persisted model.

- [#556](https://github.com/jyje/hermes-agent-helm/pull/556) [`a2aa1fc`](https://github.com/jyje/hermes-agent-helm/commit/a2aa1fcd8ac7a27624c2749b2328e0f5fd5ff913) - Fix(fireworks): Use GLM 5.3 Flash in the Fireworks example

  Use `accounts/fireworks/models/glm-5p3-flash` instead of `glm-5p2` in the Fireworks overlay. Fireworks removed GLM 5.2 from serverless starting on September 25, 2026, so the old example needs a dedicated deployment. An existing release keeps its persisted model; the guide shows how to update it.

- [#556](https://github.com/jyje/hermes-agent-helm/pull/556) [`a2aa1fc`](https://github.com/jyje/hermes-agent-helm/commit/a2aa1fcd8ac7a27624c2749b2328e0f5fd5ff913) - Fix(moa): Use models that OpenRouter lists in the MoA example

  Use `qwen/qwen4-max` instead of `qwen/qwen3-max`, which OpenRouter no longer lists, and `anthropic/claude-opus-5.6` instead of `anthropic/claude-opus-4.8` as the aggregator. An existing release keeps its persisted preset.

- [#556](https://github.com/jyje/hermes-agent-helm/pull/556) [`a2aa1fc`](https://github.com/jyje/hermes-agent-helm/commit/a2aa1fcd8ac7a27624c2749b2328e0f5fd5ff913) - Fix(upstage): Use the official Solar Mini 4.5 in the Upstage examples

  Use `solar-mini-4-5` instead of the deprecated `solar-mini-4-5-preview` in the Upstage overlay, and instead of `solar-open2` in the Argo CD example. Upstage stopped serving `solar-open2` on August 12, 2026, so that example no longer worked. An existing release keeps its persisted model.

## 1.37.2

### Fixes

- [#552](https://github.com/jyje/hermes-agent-helm/pull/552) [`251e631`](https://github.com/jyje/hermes-agent-helm/commit/251e631c4d7a050b08df02408b85a77495db72a8) - Fix(examples): Discord collaboration pairs keep handing off on Hermes v1.0.0 and later

  Set `gateway.bot_loop_guard` in `values-multi-agent-collab.yaml` and the ArgoCD `hermes-collab-pair.yaml`, so that an agent no longer ignores every handoff after the first one in a thread. If you run a copy of these examples, add `bot_replies_expect_reply: true` and `max_hops: 20` to both agents. The upgrade notes list the commands for an existing volume.

### Documentation

- [#550](https://github.com/jyje/hermes-agent-helm/pull/550) [`0d601e7`](https://github.com/jyje/hermes-agent-helm/commit/0d601e704519de02598c38ef464d1cddcb54ebcb) - Documentation(locales): The AppVersion badge in the translated chart READMEs is current again

  Show the Hermes version that the chart installs in the Korean, Japanese and Simplified Chinese chart READMEs. The badge had stayed at `v0.22.2` because an image update refreshed only the English one.

## 1.37.1

### Fixes

- [#548](https://github.com/jyje/hermes-agent-helm/pull/548) [`9b26baf`](https://github.com/jyje/hermes-agent-helm/commit/9b26baf5206651f630751f5c665c8577246cd23a) - Fix(team): Consecutive team handoffs on Hermes v1.0.0 and later

  Set `gateway.bot_loop_guard` defaults in team mode so that a member no longer ignores every handoff after the first one. Existing volumes with `bootstrap.overwrite: false` need the two commands in the upgrade notes. The Telegram team examples also stop setting `TELEGRAM_GROUP_ALLOWED_CHATS`, which let everyone in the group start work.

## 1.37.0

### Dependencies

- [#545](https://github.com/jyje/hermes-agent-helm/pull/545) [`5ceab0d`](https://github.com/jyje/hermes-agent-helm/commit/5ceab0dd4b48bdf2a1f73d54973728f45d9e1975) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v1.1.1.

## 1.36.0

### Dependencies

- [#543](https://github.com/jyje/hermes-agent-helm/pull/543) [`85388d0`](https://github.com/jyje/hermes-agent-helm/commit/85388d01059588b08728b4a7d5c5cf6465cea5e0) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v1.1.0.

## 1.35.0

### Features

- [#533](https://github.com/jyje/hermes-agent-helm/pull/533) [`269cb2f`](https://github.com/jyje/hermes-agent-helm/commit/269cb2feacba89869e244db8787018ea0a5dff59) - Feature(docs): Connect Hermes Mobile to the gateway Webapp

  Add a "Connect Hermes Mobile" guide and `values-webapp-oauth.yaml`, a Webapp Ingress example with Nous Portal OAuth sign-in. Password sign-in is now described as trusted-network only.

- [#540](https://github.com/jyje/hermes-agent-helm/pull/540) [`c2bab40`](https://github.com/jyje/hermes-agent-helm/commit/c2bab406a8e014feafa0ae1edadf2016a355fcd8) - Feature(values): Webapp values

  Add an opt-in `webapp` block for the Hermes Webapp on port 9120, used by the browser, Hermes Desktop and Hermes Mobile. It sets `config.webapp`, adds the Service port, derives the public URL from an Ingress path to that port, and offers a readiness probe on `/api/health`. Existing `config.webapp` settings keep working and win over the new values. `values-networkpolicy-webapp.yaml` shows the inbound rule. On an existing release, enable it with `--set bootstrap.overwrite=true`, which replaces the `config.yaml` on the volume.

### Fixes

- [#542](https://github.com/jyje/hermes-agent-helm/pull/542) [`951b020`](https://github.com/jyje/hermes-agent-helm/commit/951b02024ac906055a3c3cb7ea61960e17a91b36) - Fix(gemini): Use Gemini Helium in the Gemini example

  Use the stable `gemini-helium` model instead of `gemini-2.5-flash` in the Gemini overlay, its Argo CD example, and the README command. Google shut 2.5 Flash down on December 1, 2026 and now routes it to `gemini-3.5-flash-lite`. Helium needs Hermes v1.0.8 or later and costs more; the guide lists the price and the cheaper option. An existing release keeps its persisted model.

- [#539](https://github.com/jyje/hermes-agent-helm/pull/539) [`7030edf`](https://github.com/jyje/hermes-agent-helm/commit/7030edf89220d73213616d6891ff4523f5a23dea) - Fix(persistence): Keep hermes chat working on world-writable volumes

  Remove group and other write access from `HERMES_HOME` at startup when the volume (for example `local-path` or `emptyDir`) left it world-writable and the runtime user owns it. Containers that wrote into that directory as a different user need their own directory.

### Dependencies

- [#532](https://github.com/jyje/hermes-agent-helm/pull/532) [`a282a68`](https://github.com/jyje/hermes-agent-helm/commit/a282a685c2dccd56977e8826d93984e015581a7d) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v1.0.8.

### Documentation

- [#539](https://github.com/jyje/hermes-agent-helm/pull/539) [`7030edf`](https://github.com/jyje/hermes-agent-helm/commit/7030edf89220d73213616d6891ff4523f5a23dea) - Documentation(upgrade): Keep LSP settings on Hermes v1.0.8

  Hermes v1.0.8 resets `lsp.enabled: true` and `lsp.install_strategy: auto` when `config.yaml` carries no `_config_version`, which is how the chart seeds it. The upgrade notes now show how to keep them.

## 1.34.0

### Features

- [#527](https://github.com/jyje/hermes-agent-helm/pull/527) [`6ee6c68`](https://github.com/jyje/hermes-agent-helm/commit/6ee6c688f73e86037464dea588c4b1dc11fa4cdb) - Feature(values): Add Webapp Ingress and HTTPRoute examples

  Add `values-webapp-ingress.yaml` and `values-webapp-httproute.yaml` to expose the Hermes Webapp (port 9120) with password sign-in, `config.webapp.public_url` and a trusted proxy. The listener guide now has a Gateway API HTTPRoute section and an updated Ingress check. Both routes were re-checked with Hermes v1.0.3: signed-out requests go to sign-in, session cookies are `Secure` and `HttpOnly` behind a trusted proxy, and a WebSocket upgrade works with a single-use ticket.

### Dependencies

- [#514](https://github.com/jyje/hermes-agent-helm/pull/514) [`6b0de80`](https://github.com/jyje/hermes-agent-helm/commit/6b0de80e670c11633bf22d12b6bd1e1b160967c9) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v1.0.3.

- [#515](https://github.com/jyje/hermes-agent-helm/pull/515) [`5beec98`](https://github.com/jyje/hermes-agent-helm/commit/5beec98a7e82019a9135ebec87004fce5ae8000d) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v1.0.4.

- [#519](https://github.com/jyje/hermes-agent-helm/pull/519) [`799a14f`](https://github.com/jyje/hermes-agent-helm/commit/799a14f0cbf119c1d9cd505c9acf188ea4e671fb) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v1.0.5.

- [#521](https://github.com/jyje/hermes-agent-helm/pull/521) [`fdf7f31`](https://github.com/jyje/hermes-agent-helm/commit/fdf7f317dc31b39b12495f0b16426a7799f26c20) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v1.0.6.

- [#525](https://github.com/jyje/hermes-agent-helm/pull/525) [`ef9b8a0`](https://github.com/jyje/hermes-agent-helm/commit/ef9b8a0f0db177617e1425fab35d4cd8e21c21dd) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v1.0.7.

### Documentation

- [#523](https://github.com/jyje/hermes-agent-helm/pull/523) [`70c564f`](https://github.com/jyje/hermes-agent-helm/commit/70c564f7cdb2da7b3556a950594f9e48dd278fe5) - Documentation(docs): Note that plugins update themselves since Hermes v1.0.4

  Add a Hermes v1.0.4 upgrade note: the gateway now updates installed plugins every 24 hours, so pinning the image no longer pins plugin code. The note shows how to turn updates off with `config.plugins.auto_apply` or `config.plugins.auto_update_check_hours`, and mentions the voice-only config schema migration from 57 to 59.

## 1.33.0

### Dependencies

- [#509](https://github.com/jyje/hermes-agent-helm/pull/509) [`8b44278`](https://github.com/jyje/hermes-agent-helm/commit/8b442786993217fd93c5cb11958fc99ae354635f) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v1.0.2.

## 1.32.0

### Features

- [#507](https://github.com/jyje/hermes-agent-helm/pull/507) [`9c45c92`](https://github.com/jyje/hermes-agent-helm/commit/9c45c9232ae4ff9ab89d5d3fff9a1227a20635f9) - Feature(values): Feishu and Weixin examples

  Add ready-to-adapt values files that run Hermes as a Feishu / Lark bot or a Weixin (WeChat) bot.

### Dependencies

- [#484](https://github.com/jyje/hermes-agent-helm/pull/484) [`82c4cca`](https://github.com/jyje/hermes-agent-helm/commit/82c4cca13f686af6374974a79ebdbe7658e06fdd) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v1.0.0.

### Documentation

- [#506](https://github.com/jyje/hermes-agent-helm/pull/506) [`fe6a3ed`](https://github.com/jyje/hermes-agent-helm/commit/fe6a3ed04db14a456d174b3614bda7cd59d6fc41) - Documentation(docs): Hermes v1.0.0 upgrade notes

  Explain what changes with Hermes v1.0.0, including the Gemini plugin, the deprecated web dashboard and platforms that need a plugin installed by hand.

## 1.31.0

### Fixes

- [#482](https://github.com/jyje/hermes-agent-helm/pull/482) [`2b08a7d`](https://github.com/jyje/hermes-agent-helm/commit/2b08a7ddc32ad251d985041f8c3f80a6316e281a) - Fix(persistence): Support a non-root Hermes home on hardened PVCs

  Opt in to `persistence.subPath` when a root-owned PVC mount blocks Gateway attachment under Pod Security Standards `restricted`. The default layout is unchanged, and existing data is not moved.

## 1.30.0

### Dependencies

- [#477](https://github.com/jyje/hermes-agent-helm/pull/477) [`9211010`](https://github.com/jyje/hermes-agent-helm/commit/921101046fcc1ade38209fcd473f3ca9a327fb1a) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v0.23.6.

## 1.29.2

### Fixes

- [#475](https://github.com/jyje/hermes-agent-helm/pull/475) [`70832b4`](https://github.com/jyje/hermes-agent-helm/commit/70832b49a36c97ce3421337e5cf4f9ffa00b2835) - Fix(copilot): Use MAI Code 2 Flash in the GitHub Copilot example

  Use `mai-code-2-flash` instead of `gpt-4o` in the Copilot overlay and its Argo CD example. It passed a chat turn and a tool call on Copilot Pro and was not checked on Copilot Free. The guide lists other model IDs from the Pro catalog and notes that an existing release keeps its persisted model.

## 1.29.1

### Features

- [#473](https://github.com/jyje/hermes-agent-helm/pull/473) [`012186f`](https://github.com/jyje/hermes-agent-helm/commit/012186f5cbfdd5705dcbc0bdcaec68c88c4dea80) - Feature(openrouter): Free model in the OpenRouter example

  Use the free `nvidia/nemotron-3.5-super-vl:free` route instead of `openai/gpt-4o-mini` in the OpenRouter overlay and its Argo CD example, so the example costs nothing to try. The guide explains free-route rate limits, points to a paid route for steady use, and notes that an existing release keeps its persisted model.

### Fixes

- [#471](https://github.com/jyje/hermes-agent-helm/pull/471) [`6e3bcd2`](https://github.com/jyje/hermes-agent-helm/commit/6e3bcd2d021677fc3a95684bb9041d0484177b63) - Fix(team): Replace the retired GLM 5.2 model in the NIM team examples

  Use `nvidia/nemotron-3-ultra-550b-a55b` in the Discord and Telegram team leader and member overlays, because NVIDIA NIM retired `z-ai/glm-5.2` on 2026-08-21. Existing teams keep the model stored on each agent's volume; the team guide explains how to update it.

- [#472](https://github.com/jyje/hermes-agent-helm/pull/472) [`bd2405e`](https://github.com/jyje/hermes-agent-helm/commit/bd2405e50281d1c9e3189865f509c1232f907fc6) - Fix(upstage): Use Solar Mini 4.5 in the Upstage example

  Use `solar-mini-4-5-preview` instead of `solar-pro3` in the Upstage overlay and its Argo CD example. Solar Mini 4.5 passed a chat turn and a tool call round trip; the guide notes that it is a preview ID and that an existing release keeps its persisted model.

## 1.29.0

### Dependencies

- [#469](https://github.com/jyje/hermes-agent-helm/pull/469) [`c52c98c`](https://github.com/jyje/hermes-agent-helm/commit/c52c98c253757e195235072cc0e8923a8406db14) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v0.23.5.

### Documentation

- [#467](https://github.com/jyje/hermes-agent-helm/pull/467) [`8142d62`](https://github.com/jyje/hermes-agent-helm/commit/8142d629dbff340d75778d30e6b540aa8a6c0853) - Documentation(docs): Provider contract checks on the roadmap

  See provider contract checks on the project roadmap, with Vertex AI as the first covered provider and a note that it is a mock check, not live inference.

## 1.28.0

### Fixes

- [#452](https://github.com/jyje/hermes-agent-helm/pull/452) [`38779e8`](https://github.com/jyje/hermes-agent-helm/commit/38779e8ba05975021bb272d6134ff9a4e8ef8386) - Fix(vertex): Replace the retired Gemini 2.5 Flash example model

  Use Gemini 3.8 Flash in the Vertex example and document how to select a supported region and update a model stored on an existing volume. No chart-wide defaults change.

### Dependencies

- [#463](https://github.com/jyje/hermes-agent-helm/pull/463) [`4f7d5c1`](https://github.com/jyje/hermes-agent-helm/commit/4f7d5c1d1ceb09a80d93cde0cf2c685430226407) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v0.23.4.

### Documentation

- [#451](https://github.com/jyje/hermes-agent-helm/pull/451) [`b2fce74`](https://github.com/jyje/hermes-agent-helm/commit/b2fce74a0ca197b0ab26291f852f92fea612e1ea) - Documentation(a2a): Push callback URL checks

  Explain private-address and redirect restrictions for outbound A2A callbacks.

- [#450](https://github.com/jyje/hermes-agent-helm/pull/450) [`dd4da40`](https://github.com/jyje/hermes-agent-helm/commit/dd4da40a0f6e8f50f870e8b427076a81d16a8d6c) - Documentation(auth): Basic sign-in after upgrading to Hermes v0.23.2

  Explain when Dashboard and Webapp users should sign in again with their existing credentials after an upgrade.

- [#461](https://github.com/jyje/hermes-agent-helm/pull/461) [`504fefb`](https://github.com/jyje/hermes-agent-helm/commit/504fefbfbd3a5b8621aca777ad857b2275f19e7e) - Documentation(docs): say how the Vertex example is checked

  Add a Verification section to the Google Vertex AI guide and a line to the README's end-to-end bullet. CI now checks the Vertex example offline against a local mock, so a change to the overlay or the Hermes image that breaks the request route or model is caught before it ships. The check does not cover IAM or live inference.

## 1.27.0

### Dependencies

- [#455](https://github.com/jyje/hermes-agent-helm/pull/455) [`bc5be1e`](https://github.com/jyje/hermes-agent-helm/commit/bc5be1e737fd9f95c7e01cd0b6aedaa788ed5944) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v0.23.3.

## 1.26.0

### Dependencies

- [#443](https://github.com/jyje/hermes-agent-helm/pull/443) [`43da8e6`](https://github.com/jyje/hermes-agent-helm/commit/43da8e68d6e28a3180ed8abf394c1d4ccdc186fd) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v0.23.2.

## 1.25.0

### Fixes

- [#440](https://github.com/jyje/hermes-agent-helm/pull/440) [`f52bba6`](https://github.com/jyje/hermes-agent-helm/commit/f52bba635f1e2632e301675a11ec4cb3bfe5abaf) - Fix(chart): Give the Helm test Job more memory headroom

  Raise the test Job's default memory limit from 1Gi to 1536Mi. On the current Hermes image `hermes doctor` peaked between about 640 and 780 MiB, which left less than 1.5 times headroom under 1Gi. The request stays at 128Mi.

### Dependencies

- [#441](https://github.com/jyje/hermes-agent-helm/pull/441) [`7e6ad1a`](https://github.com/jyje/hermes-agent-helm/commit/7e6ad1a48d7fee2b592f5cf87cf2969df2763a7f) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v0.23.1.

## 1.24.0

### Features

- [#430](https://github.com/jyje/hermes-agent-helm/pull/430) [`0dd16a0`](https://github.com/jyje/hermes-agent-helm/commit/0dd16a0a2322483af64549c973b152645abdb49b) - Feature(tests): Isolate optional Helm test diagnostics

  Enable `tests.isolateDoctor` on Kubernetes 1.33 or later to keep a diagnostic container failure from ending the required Helm test checks.

### Fixes

- [#427](https://github.com/jyje/hermes-agent-helm/pull/427) [`9be24f0`](https://github.com/jyje/hermes-agent-helm/commit/9be24f0e2101fc0770bdaa365c4a2c382cff975c) - Fix(a2a): Authorize named peers in the A2A example

  Pair per-peer tokens from an external Secret with matching trusted peer names so authenticated clients can send work through the example Service.
  When switching from the shared-token example, update the existing Secret and clients before applying the new overlay.

### Dependencies

- [#419](https://github.com/jyje/hermes-agent-helm/pull/419) [`95da257`](https://github.com/jyje/hermes-agent-helm/commit/95da2572cd3d699558be5934a34e851dd254c965) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v0.22.6.

- [#420](https://github.com/jyje/hermes-agent-helm/pull/420) [`1583ef3`](https://github.com/jyje/hermes-agent-helm/commit/1583ef38ef8e2bdbfce30c5278122371db8f5ec6) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v0.22.7.

- [#421](https://github.com/jyje/hermes-agent-helm/pull/421) [`31a7669`](https://github.com/jyje/hermes-agent-helm/commit/31a766913f945aaaa5c6b7dff32135f1ba050c7b) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v0.23.0.

### Documentation

- [#436](https://github.com/jyje/hermes-agent-helm/pull/436) [`ec5329b`](https://github.com/jyje/hermes-agent-helm/commit/ec5329b11d5a0599608e290542537d660bc4d3c1) - Documentation(copilot): Japanese and Simplified Chinese setup guides

  Read the Copilot Labs plugin setup and device login guidance in Japanese or Simplified Chinese.

- [#429](https://github.com/jyje/hermes-agent-helm/pull/429) [`8e2ddc8`](https://github.com/jyje/hermes-agent-helm/commit/8e2ddc80214e950127133e680a3534f8eea28dac) - Documentation(copilot): Explain the GitHub Copilot Labs plugin

  Keep the existing provider and token settings when upgrading to Hermes v0.23.0, and allow plugin installation on first startup when egress is restricted.

- [#428](https://github.com/jyje/hermes-agent-helm/pull/428) [`6e0c7a7`](https://github.com/jyje/hermes-agent-helm/commit/6e0c7a72fac1e5ed0a33ae4f8f8c34c926a866bb) - Documentation(upgrade): Explain the Hermes v0.23.0 upgrade

  Check persisted session pruning settings, move browser workflows to `browser_exec`, and update MCP clients to use `hermes mcp-serve` before upgrading.

- [#434](https://github.com/jyje/hermes-agent-helm/pull/434) [`47fc6f4`](https://github.com/jyje/hermes-agent-helm/commit/47fc6f4c3047f86a4f0d556d3cffdd2e638a2363) - Documentation(config): Optional Remote Config backend

  Show how to configure the Hermes Remote Config backend and explain how it affects local bootstrap and Helm tests.

- [#432](https://github.com/jyje/hermes-agent-helm/pull/432) [`481e1b6`](https://github.com/jyje/hermes-agent-helm/commit/481e1b66183e134114356ed7f4bd26366d9df173) - Documentation(webapp): Guide HTTPS Ingress setup

  Route Webapp traffic through a trusted TLS proxy, keep session cookies secure,
  and verify the authenticated WebSocket path before sharing access.

- [#431](https://github.com/jyje/hermes-agent-helm/pull/431) [`3cc8a47`](https://github.com/jyje/hermes-agent-helm/commit/3cc8a477731fd5da1c105242c5344faed6d5a5f7) - Documentation(webapp): Add a private Webapp example

  Use a ClusterIP, local port forward and credentials from an external Secret to try the Hermes v0.23.0 Webapp on a trusted cluster.

## 1.23.0

### Features

- [#412](https://github.com/jyje/hermes-agent-helm/pull/412) [`0af42ea`](https://github.com/jyje/hermes-agent-helm/commit/0af42ea63a14d462d07a373460f55d4e6190d621) - Feature(values): ConfigMap, Secret and ExternalSecret annotations

  Set `configMapAnnotations` to add annotations to every ConfigMap the chart renders (config, device login script, team skill), `secretAnnotations` for the env Secret, and `externalSecret.annotations` for the ExternalSecret, for example Argo CD sync waves so these objects exist before the workload. All three default to `{}` and take string values, so existing installs render the same objects. With `externalSecret.enabled` the Secret is created by the External Secrets Operator, so use `externalSecret.annotations` there.

- [#413](https://github.com/jyje/hermes-agent-helm/pull/413) [`bdb25e8`](https://github.com/jyje/hermes-agent-helm/commit/bdb25e83da1cba6af111cbee57828f60f30c00a8) - Feature(values): NetworkPolicy and test Job annotations

  Set `networkPolicy.annotations` to add annotations to the NetworkPolicy, and `tests.annotations` to add annotations to the Helm test Job. The Job's own Helm and Argo CD hook annotations are always set, and a key in `tests.annotations` that repeats one of them is ignored. Both default to `{}` and take string values, so existing installs render the same objects.

- [#411](https://github.com/jyje/hermes-agent-helm/pull/411) [`0c58ed1`](https://github.com/jyje/hermes-agent-helm/commit/0c58ed17b30ff9b332e7f3b01c5c9ad04afc4f5d) - Feature(values): PVC annotations

  Set `persistence.annotations` to add annotations to the PersistentVolumeClaim, or to the StatefulSet's volumeClaimTemplate, for example backup tool hints or `helm.sh/resource-policy: keep`. Set `team.sharedVolume.annotations` to do the same for the shared team volume; its `helm.sh/resource-policy: keep` annotation from `retain: true` is always kept. Both default to `{}`, so existing installs render the same objects. Kubernetes does not allow changing a StatefulSet's volumeClaimTemplates, so set the annotations at install time.

### Fixes

- [#410](https://github.com/jyje/hermes-agent-helm/pull/410) [`2cbf96a`](https://github.com/jyje/hermes-agent-helm/commit/2cbf96a1040830ef870ac5479519b99f610dda79) - Fix(values): Validate annotation and label values as strings

  The values schema now requires string values in `serviceAccount.annotations`, `service.annotations`, `ingress.annotations`, `httpRoute.annotations`, `podAnnotations`, `deploymentAnnotations` and `podLabels`. A number or boolean there, for example from `--set key=true`, is now rejected by `helm` with the offending path, instead of rendering and failing later when Kubernetes applies the object. Use `--set-string` or quote the value in a values file.

- [#416](https://github.com/jyje/hermes-agent-helm/pull/416) [`776cd19`](https://github.com/jyje/hermes-agent-helm/commit/776cd19dfe0fd7e694880c0258ef44f1925a264c) - Fix(chart): give the Helm test Job 1Gi of memory

  Raise the test Job's default memory limit from 512Mi to 1Gi. `hermes doctor` was killed with `OOMKilled` at the old limit, so `helm test` failed on a fresh install.

## 1.22.0

### Dependencies

- [#399](https://github.com/jyje/hermes-agent-helm/pull/399) [`735a35a`](https://github.com/jyje/hermes-agent-helm/commit/735a35aae69be3d6e8baa8d95ca7f0d5ba946713) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v0.22.3.

- [#399](https://github.com/jyje/hermes-agent-helm/pull/399) [`735a35a`](https://github.com/jyje/hermes-agent-helm/commit/735a35aae69be3d6e8baa8d95ca7f0d5ba946713) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v0.22.4.

- [#399](https://github.com/jyje/hermes-agent-helm/pull/399) [`735a35a`](https://github.com/jyje/hermes-agent-helm/commit/735a35aae69be3d6e8baa8d95ca7f0d5ba946713) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Dependency(image): Update the default Hermes Agent image

  Update the default Hermes Agent image to v0.22.5.

### Documentation

- [#397](https://github.com/jyje/hermes-agent-helm/pull/397) [`5bb6433`](https://github.com/jyje/hermes-agent-helm/commit/5bb64330f64bd9d16d0601d53b7ab6eccee31c40) - Documentation(docs): Codex same-account refresh checked after one day

  Record that three releases logged in to one ChatGPT account still refreshed their credentials right after login, an hour later and a day later. Several releases on one account worked in this check, and one account per release is still preferred for a team because it isolates a single login failure.

- [#398](https://github.com/jyje/hermes-agent-helm/pull/398) [`74e69e8`](https://github.com/jyje/hermes-agent-helm/commit/74e69e804ebe72a7b6d96ce871dfe3329a9a15ff) - Documentation(docs): README summary says what you get

  Rewrite the README summary to lead with the concrete things the chart does: pick a provider from the ready-to-adapt examples, connect Discord or Telegram, sign in with Codex or Copilot from a chat message, scale down to one small node or group instances into a team, and a fresh-cluster install before and after every release. The Korean, Japanese and Chinese READMEs have the same edit.

## 1.21.0

### Features

- [#390](https://github.com/jyje/hermes-agent-helm/pull/390) [`acccd84`](https://github.com/jyje/hermes-agent-helm/commit/acccd84696f466447c0f84b957288819c332416e) - Feature(networking): Native messenger webhook deployment example

  Add an opt-in Telegram webhook overlay with explicit receiver, Service and TLS Ingress wiring. Document the public listener inventory, authentication and port collisions at the pinned Hermes version, and distinguish native messenger receivers from the generic webhook adapter. Existing chart defaults remain unchanged.

- [#377](https://github.com/jyje/hermes-agent-helm/pull/377) [`0237344`](https://github.com/jyje/hermes-agent-helm/commit/0237344440cbd1ae31f1b4142c80c559ebbbbd51) - Feature(test): Helm test guards the two paths that depend on the Hermes image

  The Helm test Job now checks, only when the feature is on, that the pinned Hermes image still provides the helpers the OpenAI Codex device login imports from `hermes_cli.auth`, and that Hermes discovers and fires the seeded `gateway:startup` ready-message hook. Both run in CI on every image bump, in the post-release verification, and in your own `helm test`. A failure names what is missing instead of breaking the login or the ready message silently.

### Documentation

- [#369](https://github.com/jyje/hermes-agent-helm/pull/369) [`b3c87d9`](https://github.com/jyje/hermes-agent-helm/commit/b3c87d950ae76566027d1bedc1c674a3bdee87b5) - Documentation(locales): Bring the Korean, Japanese and Chinese chart READMEs level with English

  Every chart README now has the same sections, tables and examples in the same order. The Korean README gains the "Gateway lifecycle" section. The Japanese and Chinese READMEs gain the current device-flow section (provider and channel matrix, Telegram notify, ready message), the Telegram team guide and the OpenAI Codex Telegram team example, the recovery steps for a config older than the migration floor, and the Telegram team and ApplicationSet rows in the examples table. All four now say that the dashboard is upstream Hermes' own and the chart only switches it on and exposes it. The obsolete Nous guest-onboarding example is retired in this release, as documented below.

- [#388](https://github.com/jyje/hermes-agent-helm/pull/388) [`3363d0c`](https://github.com/jyje/hermes-agent-helm/commit/3363d0cc00b94a9eb9d94c9786228e9bb3a98ac3) - Documentation(locales): Keep one canonical contributor guide

  Link Korean contributors to the maintained English guide instead of a stale copy. Keep the other Korean contributor pages translated and explain the native-review status and English source of truth on Japanese and Simplified Chinese entry pages.

- [#371](https://github.com/jyje/hermes-agent-helm/pull/371) [`d107f47`](https://github.com/jyje/hermes-agent-helm/commit/d107f47554e96cec1da393a54f91b3494f33dd3c) - Documentation(auth): Codex and Copilot pages mention Telegram

  The OpenAI Codex and GitHub Copilot provider pages (English and Korean) and the header comments of `values-openai-codex.yaml` and `values-github-copilot.yaml` described a Discord-only flow. They now say the login code and the ready message can go to Discord or Telegram, with the settings to switch.

- [#379](https://github.com/jyje/hermes-agent-helm/pull/379) [`9975302`](https://github.com/jyje/hermes-agent-helm/commit/997530277802a90e11b3d334a4cb5923b81b8484) - Documentation(readme): Show the latest released chart's Hermes version

  Add a final Hermes Agent badge to the centered README headers. Read appVersion from the published Helm repository index so the badge follows the latest released chart without advertising an unreleased image update.

- [#379](https://github.com/jyje/hermes-agent-helm/pull/379) [`848f559`](https://github.com/jyje/hermes-agent-helm/commit/848f559741ab9f5b080ed9e9e1334575903196d8) - Documentation(readme): Link every star prompt to the GitHub project

  Link the project name and star action in every root and chart README locale to the same absolute GitHub repository URL. Keep the destination consistent when reading on GitHub, Artifact Hub, packaged chart pages, or the documentation site.

- [#364](https://github.com/jyje/hermes-agent-helm/pull/364) [`9f1b651`](https://github.com/jyje/hermes-agent-helm/commit/9f1b651102c94e9970e28526aaa44c50576f0d02) - Documentation(readme): The root README says Telegram works for login and teams

  The root README (English, Korean, Japanese, Simplified Chinese) no longer says the device-login code goes only to Discord or that Telegram team orchestration is separate. It now says the code and an opt-in ready message can go to Discord or Telegram, that all four combinations of the two providers and two messengers were run on a real cluster, and that leader teams completed a live handoff on both Discord and Telegram.

- [#391](https://github.com/jyje/hermes-agent-helm/pull/391) [`f45edec`](https://github.com/jyje/hermes-agent-helm/commit/f45edec4d5c8b50794cc586a93b10b9ca936c099) - Documentation(i18n): Refresh Japanese and Simplified Chinese entry pages

  Read the missing browser-dashboard guidance and feature-gated image compatibility test descriptions in Japanese and Simplified Chinese. Refresh the environment reference version and translation provenance after auditing every translated entry page against its English source; keep generated Values tables in English and the English fallback explicit.

- [#381](https://github.com/jyje/hermes-agent-helm/pull/381) [`a733bda`](https://github.com/jyje/hermes-agent-helm/commit/a733bdaf587b8751e6224778aa9407fd6cc41f05) - Documentation(providers): Retire the removed Nous guest-onboarding example

  Remove the zero-key Nous gateway overlay and its provider/environment/example listings. Hermes v0.22 restricts free onboarding to desktop and removes HERMES_GUEST_ONBOARDING. Use a supported provider overlay with your own credentials, and follow the upgrade note when replacing an existing values-nous.yaml override.

- [#383](https://github.com/jyje/hermes-agent-helm/pull/383) [`c017504`](https://github.com/jyje/hermes-agent-helm/commit/c01750499ee5af1acdf9c942208329023f4580b3) - Documentation(upgrade): Explain the v0.22.1 persisted-session exception

  Warn deployments that ran Hermes v0.22.1 about the upstream session-deletion limitation in v0.22.2. Distinguish that history from fresh installations and direct upgrades, preserve backups, and avoid unsupported database deletion or rollback advice.

- [#363](https://github.com/jyje/hermes-agent-helm/pull/363) [`2c50cf6`](https://github.com/jyje/hermes-agent-helm/commit/2c50cf60a1671b605302f6cc10319d772eda09c3) - Documentation(chart): Upgrade notes for Hermes v0.22

  Read the new "Upgrade notes" section before moving an existing release to the `v0.22.2` image: Hermes now prunes ended sessions older than 90 days at startup (`sessions.auto_prune`), with steps to keep them on an existing volume. It also covers the retired idle/daily session resets, the single multiplexed gateway, semver image tags, and the dashboard security fixes. The stale `SESSION_IDLE_MINUTES` row is removed from the environment variable table.

- [#380](https://github.com/jyje/hermes-agent-helm/pull/380) [`5c754d0`](https://github.com/jyje/hermes-agent-helm/commit/5c754d05f6462d0fc1ee3fc6aa03e19c8975c9ad) - Documentation(locales): The Values table in the translated chart READMEs is current again

  The Korean, Japanese and Simplified Chinese chart READMEs carried a hand-copied Values table that had drifted: it lacked the `dashboard.*`, `readyNotify.*` and other newer rows and still showed the old Copilot `validateUrl` default. `make docs` now copies the generated English table into them, and CI fails if a copy differs, so they stay in step with `values.yaml`.

## 1.20.0

### Documentation

- [#356](https://github.com/jyje/hermes-agent-helm/pull/356) [`ab22fe3`](https://github.com/jyje/hermes-agent-helm/commit/ab22fe305f105f72d4d9da3b3b76181ef16d53c1) - Documentation(image): Describe upstream's switch to semver image tags

  Explain that upstream Hermes Agent images use semver tags (for example `v0.22.2`) since October 2026, while images up to `v2026.9.24` keep their date-based tags. Set `image.tag` to either form; the default still follows `appVersion`.

### Other

- [#359](https://github.com/jyje/hermes-agent-helm/pull/359) [`3018af5`](https://github.com/jyje/hermes-agent-helm/commit/3018af5fbf25506b390d91c1579eb2d183f8ab0a) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Update the default Hermes Agent image to v0.22.2.

## 1.19.0

### Features

- [#353](https://github.com/jyje/hermes-agent-helm/pull/353) [`0c41750`](https://github.com/jyje/hermes-agent-helm/commit/0c41750bf0252fcd638fd1cb3b46568784306dd6) - thanks [@kaiehrhardt](https://github.com/kaiehrhardt)! - Feature(values): HTTPRoute annotations

  Set `httpRoute.annotations` to add annotations to the HTTPRoute, for example for external-dns or Gateway implementation-specific settings. The default `{}` renders no annotations.

### Fixes

- [#350](https://github.com/jyje/hermes-agent-helm/pull/350) [`30af4f4`](https://github.com/jyje/hermes-agent-helm/commit/30af4f471b29b7f3f3110837a59f1d043889d7a5) - Fix(auth): Copilot device login no longer repeats on every restart

  The default `validateUrl` for `github-copilot` was `https://api.github.com/copilot_internal/v2/token`. On a GitHub Copilot Free account that endpoint answered 403 for a valid token, and the init container treats 403 as invalid, so every restart asked for a new login code. The default is now `https://api.github.com/user`, which answers 401 only for a revoked token and does not depend on the Copilot plan.

### Documentation

- [#351](https://github.com/jyje/hermes-agent-helm/pull/351) [`0752db1`](https://github.com/jyje/hermes-agent-helm/commit/0752db1f46966eb7a89711ac83d768b898b691e2) - Documentation(copilot): Later starts and Telegram delivery

  The GitHub Copilot page (English and Korean) now explains that a later start validates the stored token against `api.github.com/user` and only a revoked token starts a new login, and it shows how to deliver the login code and the ready message through Telegram instead of Discord.

- [#348](https://github.com/jyje/hermes-agent-helm/pull/348) [`d212d02`](https://github.com/jyje/hermes-agent-helm/commit/d212d02953d37da6d314a2f65a9661849c9ca313) - Documentation(dashboard): Show how the chart exposes the dashboard instead of a screenshot gallery

  Replace the six web dashboard screenshots in the chart and repository READMEs with one architecture diagram: Browser, Ingress or HTTPRoute, a Service on port 9119, and the dashboard process running next to `hermes gateway run` in one pod, both sharing the `HERMES_HOME` volume, with the required auth gate and the values that drive each piece. The introduction now states that the dashboard is upstream Hermes' own and the chart only enables and exposes it. The diagram is also added to the English and Korean dashboard guides.

- [#352](https://github.com/jyje/hermes-agent-helm/pull/352) [`eca931b`](https://github.com/jyje/hermes-agent-helm/commit/eca931b49431284272a45e656a2abf3233c8c64a) - Documentation(auth): Which device-flow provider and channel combinations work

  The README now lists the four combinations of OpenAI Codex and GitHub Copilot with Discord and Telegram, all run on a real cluster, with a Telegram install example and the Discord allowed-user pitfall.

## 1.18.0

### Features

- [#311](https://github.com/jyje/hermes-agent-helm/pull/311) [`e584932`](https://github.com/jyje/hermes-agent-helm/commit/e5849321039d8754a185bc692895f1e1eddbdaaa) - Feature(team): Telegram team collaboration

  Support Telegram-specific team routing with per-bot examples, a shared-assistant example, and an ArgoCD ApplicationSet.

- [#343](https://github.com/jyje/hermes-agent-helm/pull/343) [`a901677`](https://github.com/jyje/hermes-agent-helm/commit/a901677dfa0a4dde22b7e5c299663dd673339743) - Feature(auth): Telegram delivery for device-flow login

  Add `auth.deviceFlow.notify: telegram`. The `auth-device-login` init container now posts the verification URL and one-time code to the Telegram home channel, reusing `TELEGRAM_BOT_TOKEN` and `TELEGRAM_HOME_CHANNEL`, so a Telegram-only agent no longer has to read the code from the init container logs. The message is sent with `sendMessage` only and never polls, so it does not conflict with the running agent. The code is still printed to the init container logs as before. Login prompts now also name the release (the team identity, or the release name outside team mode), so several parallel logins can be told apart.

- [#345](https://github.com/jyje/hermes-agent-helm/pull/345) [`03edab3`](https://github.com/jyje/hermes-agent-helm/commit/03edab30270a376902902c7fc83ae069f98ab270) - Feature(auth): Ready message when the gateway starts

  Add `readyNotify.enabled` (off by default) and `readyNotify.notify` (`discord` or `telegram`, or follow `auth.deviceFlow.notify`). The chart seeds a `gateway:startup` hook that posts one line to the home channel when the gateway is up, so you know when to talk to the agent after a first start that can take minutes. Hermes itself only announces restarts. The hook reuses the bot credentials already configured, never logs the token, and does nothing unless enabled.

### Documentation

- [#344](https://github.com/jyje/hermes-agent-helm/pull/344) [`959738a`](https://github.com/jyje/hermes-agent-helm/commit/959738a16d54098ba16b3e3786f2878d4c6cd624) - Documentation(values): OpenAI Codex context window, login expiry, and shared accounts

  Explain in `values-openai-codex.yaml` how to opt in to Hermes' `-900k` model variant (for example `gpt-6-luna-900k`) and why `compression.threshold_tokens` must be raised with it. The comments say the suffix is a Hermes alias, not an OpenAI model name, that it uses subscription quota faster, and that upstream is still refining it. The Codex docs page (English and Korean) also explains that a login code expires after about 15 minutes and is replaced automatically, and what to know when several releases log in to the same ChatGPT account.

- [#339](https://github.com/jyje/hermes-agent-helm/pull/339) [`137a709`](https://github.com/jyje/hermes-agent-helm/commit/137a709d171a286ab6194c1f017c4bda6b5a6730) - Documentation(readme): Introduce the web dashboard

  Mention the web dashboard where users first look: the Summary of the root README, the TL;DR of the chart README (so it shows on Artifact Hub), and the Getting Started page. A six-screenshot gallery (Chat, Channels, Config, MCP, Skills, Files) sits under the root README paragraph and at the top of the "Expose the dashboard" section. You can chat with the agent in the browser, browse sessions, and manage its settings behind a password, Nous Portal OAuth, or your own OIDC sign-in.

- [#341](https://github.com/jyje/hermes-agent-helm/pull/341) [`9078f86`](https://github.com/jyje/hermes-agent-helm/commit/9078f861a77b7f91e8e20aeb0c3db3675c5de3ea) - Documentation(dashboard): Sign-in is shell access, profile multiplexing is on by default

  State that a signed-in dashboard user can also create shell hooks and use the Chat tab, so sign-in should be treated as shell access to the pod (dashboard page, chart README, `values-ingress.yaml`, SECURITY). Also drop the stale instruction to set `config.gateway.multiplex_profiles: true`: upstream enables profile multiplexing by default and `true` is its only valid value.

- [#346](https://github.com/jyje/hermes-agent-helm/pull/346) [`ac9d8af`](https://github.com/jyje/hermes-agent-helm/commit/ac9d8af8fbb14fb636d2e0282c42d4fd083389d5) - Documentation(team): Codex Telegram team example in the README

  Add a README example for a Telegram team where every bot signs in to OpenAI Codex on its own, with the overlay, the install loop, and the notes that matter (home channel on every release, wait for the ready message, one account per bot). The README also states what the live Telegram run did and did not cover. The Telegram member values file now sets `TELEGRAM_HOME_CHANNEL`, which stops Hermes' "no home channel" notice and gives the login and ready messages somewhere to go.

- [#340](https://github.com/jyje/hermes-agent-helm/pull/340) [`1caacf2`](https://github.com/jyje/hermes-agent-helm/commit/1caacf212cd6e49532fd0d11b869c78b6805c718) - Documentation(roadmap): Web dashboard on the roadmap

  Add the web dashboard (sign-in, Ingress, NetworkPolicy, readiness probe, and its CI scenario) to the project roadmap in English and Korean, and mention the `dashboard-ingress` scenario in the v1.0 readiness table.

## 1.17.0

### Features

- [#335](https://github.com/jyje/hermes-agent-helm/pull/335) [`501de40`](https://github.com/jyje/hermes-agent-helm/commit/501de4044053018cbacc745c85807cb55f7bad42) - Feature(values): Dashboard NetworkPolicy example and docs page

  Add `values-networkpolicy-dashboard.yaml` for exposing the dashboard through an Ingress while `networkPolicy.enabled` is on (the policy otherwise cuts the Ingress off from the dashboard), with the rules measured on a host-network controller with Calico VXLAN. Add a "Dashboard sign-in and Ingress" docs page, a dashboard section on the NetworkPolicy page, and README guidance that on an overlay CNI the pod network must be listed as a trusted proxy as well as the node network.

- [#330](https://github.com/jyje/hermes-agent-helm/pull/330) [`4a4b072`](https://github.com/jyje/hermes-agent-helm/commit/4a4b0720585630b416b936807a099904a69fe9c1) - Feature(values): OAuth and OIDC dashboard examples

  Add `values-ingress-oauth.yaml` (Nous Portal OAuth) and `values-ingress-oidc.yaml` (your own OpenID Connect provider) for exposing the dashboard through an Ingress without the shared password, the sign-in upstream recommends for an internet-facing dashboard.

- [#320](https://github.com/jyje/hermes-agent-helm/pull/320) [`f45bb5c`](https://github.com/jyje/hermes-agent-helm/commit/f45bb5c133637587a99a4eeed563cc77faf95454) - Feature(dashboard): First-class dashboard values

  Add a `dashboard` values block that starts the management dashboard, derives `config.dashboard.public_url` from the Ingress host, sets `trusted_proxies`, and fails at render time when the selected auth provider (`basic`, `oauth`, `oidc`) has no credentials, instead of leaving an Ingress that answers 502/503. Use `dashboard.auth.provider: external` when credentials come from `extraEnvFrom` or an ExternalSecret. While the dashboard is enabled the chart also renders a TCP readiness probe on `service.port` (`dashboard.readinessProbe`, an explicit `probes.readiness` wins), so the pod only joins the Service once the dashboard listens instead of answering 502 during the first start.

- [#325](https://github.com/jyje/hermes-agent-helm/pull/325) [`ea552db`](https://github.com/jyje/hermes-agent-helm/commit/ea552db58e5a1c5ddcb126b6ede817954e071126) - Feature(dashboard): Trusted proxy warning

  Print a warning in the release notes when the dashboard is served over HTTPS but no trusted proxy is set, because sign-in still works while the session cookies are not marked Secure.

### Documentation

- [#318](https://github.com/jyje/hermes-agent-helm/pull/318) [`fedde57`](https://github.com/jyje/hermes-agent-helm/commit/fedde579b506b06e6d8138a23a31aa1381ad5cf6) - Documentation(readme): Star prompt on the chart README

  Show the "Found this useful?" GitHub star prompt, with a link to the repository, at the top of the chart README so it also appears on Artifact Hub.

- [#331](https://github.com/jyje/hermes-agent-helm/pull/331) [`3afb0b0`](https://github.com/jyje/hermes-agent-helm/commit/3afb0b0f38bc329e17c0de0598581affd0f7f132) - Documentation(dashboard): Sign-in guidance

  State that the password provider is not for public internet exposure, that the OIDC provider has no user allowlist so access must be restricted at the identity provider, how a wrong issuer and an unregistered redirect URI show up, and that Nous Portal OAuth is registered with a Base URL and limits a personal-account client to its owner.

- [#330](https://github.com/jyje/hermes-agent-helm/pull/330) [`4a4b072`](https://github.com/jyje/hermes-agent-helm/commit/4a4b0720585630b416b936807a099904a69fe9c1) - Documentation(dashboard): Prefer dashboard.enabled

  Explain that setting `HERMES_DASHBOARD=1` yourself in `extraEnv` or `env` skips the readiness probe, the derived `public_url` and `trusted_proxies`, the auth-provider check, and the trusted-proxy warning, and how to add your own readiness probe if you keep the variable.

- [#333](https://github.com/jyje/hermes-agent-helm/pull/333) [`a211bdd`](https://github.com/jyje/hermes-agent-helm/commit/a211bdd6c7d35de973f5ca0381c7afce32015e52) - Documentation(dashboard): Expose the dashboard section

  Split the dense dashboard paragraph into a step-by-step "Expose the dashboard" section: choose a sign-in method, turn it on and route it, set a trusted proxy and find its address, change settings later with `bootstrap.overwrite=true` (the seeded `config.yaml` is not updated otherwise), expect a slow first start, and a symptom table.

- [#338](https://github.com/jyje/hermes-agent-helm/pull/338) [`706f4d9`](https://github.com/jyje/hermes-agent-helm/commit/706f4d94965cf2a3cd21cba2d894ebf37e074379) - Documentation(dashboard): Fix stale dashboard guidance

  Rewrite the ArgoCD ingress example so it actually enables the dashboard with its own password provider (credentials from a Secret), and correct the security docs: the dashboard binds all interfaces inside the container, an auth provider is mandatory, and `--insecure` is a deprecated no-op.

## 1.16.0

### Features

- [#310](https://github.com/jyje/hermes-agent-helm/pull/310) [`b57d192`](https://github.com/jyje/hermes-agent-helm/commit/b57d192325b285710bf742853fc2badb31ac43ed) - Feature(examples): Add a Google Chat Pub/Sub example

  Add `values-google-chat.yaml`, which runs Hermes as a Google Chat bot over a Cloud Pub/Sub pull subscription: outbound-only, no Service or Ingress, the Google Chat settings as plain env vars, an explicit `GOOGLE_CHAT_ALLOWED_USERS` allowlist, and the service-account JSON mounted read-only from an existing Secret. Its guide explains which IAM binding goes on the topic and which on the subscription, how the runtime user reads the key, and that native attachments need a separate per-user OAuth setup. Requires `v2026.9.14` or newer, whose image ships the Google Chat dependencies. English and Korean guides and every chart README's examples table are updated.

### Fixes

- [#305](https://github.com/jyje/hermes-agent-helm/pull/305) [`66ce9e6`](https://github.com/jyje/hermes-agent-helm/commit/66ce9e67acbb964463108daa404d8c27408802e7) - Fix(persistence): Migrate persisted Hermes config

  Run Hermes' non-interactive config migration after chart seeding, with backups and a documented recovery path for configs below the upstream migration floor.

### Documentation

- [#309](https://github.com/jyje/hermes-agent-helm/pull/309) [`45e4d5a`](https://github.com/jyje/hermes-agent-helm/commit/45e4d5adcde2357bf01f5ca3777f6a5752353065) - Documentation(providers): Sign in to OpenRouter from a running pod

  Document `hermes auth add openrouter --type oauth` (new in `v2026.9.14`) as an explicit, interactive procedure: install without a static key, sign in through `kubectl exec -it` with `SSH_TTY` set so Hermes uses OpenRouter's paste-the-code flow instead of an unreachable in-pod browser callback, and confirm with `hermes auth list`. Explain that this is an OAuth authorization-code flow rather than a device-code flow, so `auth.deviceFlow` does not automate it; that the result is a plain API key stored in `auth.json` on the persistent volume; and how priority, expiry and rotation behave. English and Korean OpenRouter guides are updated together.

- [#294](https://github.com/jyje/hermes-agent-helm/pull/294) [`ee644f5`](https://github.com/jyje/hermes-agent-helm/commit/ee644f543e2d7ae0da73f0a1249cd2f9dbf6299d) - Documentation(readme): Nav row line break

  Separate the language-switcher row from the repository nav row (Hermes Team, Chart docs, CONTRIBUTING, SECURITY, AGENTS) with a line break in all four root README files, instead of running both on one long line.

- [#308](https://github.com/jyje/hermes-agent-helm/pull/308) [`6992f40`](https://github.com/jyje/hermes-agent-helm/commit/6992f40fc33fbe706939fd30d5c9aca7796d5d62) - Documentation(storage): Explain which filesystems suit HERMES_HOME's SQLite databases

  Explain that a PVC access mode does not establish the file locking and shared memory that SQLite WAL needs, and how to check the filesystem actually mounted at `persistence.mountPath`. Describe what Hermes detects since `v2026.9.14` (virtiofs and 9p: fresh databases fall back to `delete` journaling, existing WAL databases are never downgraded live, WAL-required paths fail explicitly) and what it does not (NFS, CIFS), with `config.database.journal_mode: delete` for network filesystems set before the first start and an offline, scaled-to-zero conversion for existing databases. English and Korean storage guides and the `persistence` values comment are updated together.

### Other

- [#295](https://github.com/jyje/hermes-agent-helm/pull/295) [`27a0401`](https://github.com/jyje/hermes-agent-helm/commit/27a04015a020905642b3464a2480a8d76f24ae82) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Update the default Hermes Agent image to v2026.9.14.

- [#300](https://github.com/jyje/hermes-agent-helm/pull/300) [`12c50ee`](https://github.com/jyje/hermes-agent-helm/commit/12c50eee8de8605eba1621ee3dfe2e9198c35f87) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Update the default Hermes Agent image to v2026.9.21.

## 1.15.0

### Features

- [#292](https://github.com/jyje/hermes-agent-helm/pull/292) [`42f59b7`](https://github.com/jyje/hermes-agent-helm/commit/42f59b7bbb7d5277cfd8540aa612649ec5af6aca) - Feature(values): Nous free-tier overlay

  Add `values-nous.yaml`, a zero-key overlay that enables the v2026.9.11 Nous free tier (`nous/welcome` inference plus connector tools) via `HERMES_GUEST_ONBOARDING=1`, and document that env var in the README's environment variable reference.

### Documentation

- [#290](https://github.com/jyje/hermes-agent-helm/pull/290) [`713b413`](https://github.com/jyje/hermes-agent-helm/commit/713b413a7f5f4ec5a5ea0d858a866e45b4abbc67) - Documentation(docs): Japanese entry documentation

  Add Japanese entry pages and README translations, with English fallback for the remaining guides and English-first language navigation.

- [#290](https://github.com/jyje/hermes-agent-helm/pull/290) [`713b413`](https://github.com/jyje/hermes-agent-helm/commit/713b413a7f5f4ec5a5ea0d858a866e45b4abbc67) - Documentation(docs): Simplified Chinese entry documentation

  Add Simplified Chinese entry pages and README translations, preserving English reference values and the English, Korean, Japanese, Chinese language order.

### Other

- [#283](https://github.com/jyje/hermes-agent-helm/pull/283) [`4c00dee`](https://github.com/jyje/hermes-agent-helm/commit/4c00dee9830393c8829109453d698bb1eb0ef3f3) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Update the default Hermes Agent image to v2026.9.11.

## 1.14.0

### Other

- [#281](https://github.com/jyje/hermes-agent-helm/pull/281) [`cf8ea3b`](https://github.com/jyje/hermes-agent-helm/commit/cf8ea3b84f5b9e30792bce949d169d383c25336f) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Update the default Hermes Agent image to v2026.9.7.

## 1.13.0

### Features

- [#261](https://github.com/jyje/hermes-agent-helm/pull/261) [`cab6ac3`](https://github.com/jyje/hermes-agent-helm/commit/cab6ac3b4af2656f11b586f6fb27713e9c0d1133) - Feature(secrets): Render an ExternalSecret for External Secrets Operator users

  Add `externalSecret.*` values. Setting `externalSecret.enabled: true` renders
  an ExternalSecret as the sole replacement for the chart's own env Secret,
  not an addition beside it: `secret.yaml` stops rendering, `env` is ignored,
  and every chart-owned `envFrom` (main container, auth device-login init
  container, helm test Job) automatically follows the ExternalSecret's target
  name via a new `hermes-agent.envSecretName` helper - no `extraEnvFrom`
  needed. An empty `externalSecret.target.name` falls back to the chart's own
  `<fullname>-env` name; a set one is used everywhere instead. The pod
  template's `checksum/secret` annotation hashes the rendered ExternalSecret
  in this mode, so changing `target`/`data`/`dataFrom` still triggers a
  rollout. Automatic Pod restart on provider-side secret rotation is out of
  scope - pair with a reloader controller (Reloader, Stakater) for that.
  Defaults are unchanged; existing installs are unaffected.

### Fixes

- [#277](https://github.com/jyje/hermes-agent-helm/pull/277) [`95e9642`](https://github.com/jyje/hermes-agent-helm/commit/95e9642f76419108023b2d49ef4d7b62dec1e156) - Fix(config): Stop seeding agent.max_turns, following upstream's unlimited default

  The chart has seeded `config.agent.max_turns: 90` since its first commit. That
  value was a mirror of the upstream default at the time (`v2026.6.5`), not a
  chart decision, and upstream has since made `agent.max_turns` unlimited by
  default because a hard turn cap caused silent mid-task truncation; the
  `HERMES_MAX_ITERATIONS` budget (500, followed by a wrap-up grace call) and
  `agent.gateway_timeout` are the runaway guards now. The seed is removed and
  left as a commented example with that rationale, so new installs get upstream
  behaviour. Existing installs with `bootstrap.overwrite: true` (the default)
  pick up the change on their next rollout; set `config.agent.max_turns`
  explicitly to keep a cap. The README env-var row is reworded to match.

### Documentation

- [#275](https://github.com/jyje/hermes-agent-helm/pull/275) [`852fc04`](https://github.com/jyje/hermes-agent-helm/commit/852fc04cbe4c8564f4b543419208f24482342e97) - Documentation(approvals): Cover unattended_mode and protected instruction files

  Add `approvals.unattended_mode` (new upstream between v2026.8.27 and
  v2026.8.31) and `single_query_mode` to the README's "Unattended approvals"
  section next to `cron_mode`, and explain which surfaces each of the three
  "nobody can answer" switches governs: `unattended_mode` is the one that
  applies to sessions arriving through the chart's `apiServer` / `webhook`
  listeners, and it denies dangerous commands outright by default. Note that
  writes to the agent's own instruction files always require approval with no
  yolo bypass. English and Korean READMEs updated together.

- [#276](https://github.com/jyje/hermes-agent-helm/pull/276) [`266de12`](https://github.com/jyje/hermes-agent-helm/commit/266de1241e99c760c8e01c1457a4c4a29397042e) - Documentation(dashboard): Describe the real dashboard lifecycle and make values-ingress.yaml work

  The chart described the management dashboard as "binds 127.0.0.1, needs
  `--insecure` beyond that, which exposes API keys". None of that matches the
  pinned image: the dashboard is an s6 service that stays down until
  `HERMES_DASHBOARD=1`, it binds `0.0.0.0` in-container, and on any non-loopback
  bind upstream's auth gate is mandatory, so without a configured provider it
  fails closed and never listens; `--insecure` / `HERMES_DASHBOARD_INSECURE`
  are deprecated no-ops. `values-ingress.yaml` never enabled the dashboard at
  all, leaving its Ingress pointing at nothing. The example now enables the
  service, configures the bundled username/password provider through `env`, and
  sets `config.dashboard.public_url` plus a bounded `trusted_proxies` entry for
  the ingress controller (new upstream between v2026.8.27 and v2026.8.31) so
  `X-Forwarded-Proto` from a TLS-terminating ingress is honoured. Comments in
  values.yaml, `_helpers.tpl` and both READMEs are corrected to match.

- [#274](https://github.com/jyje/hermes-agent-helm/pull/274) [`ae4c209`](https://github.com/jyje/hermes-agent-helm/commit/ae4c209db5ae0da9f468ffcac00d298489bad791) - Documentation(env): Refresh the curated environment-variable table for v2026.8.31

  Re-check the chart README's "Environment variables" teaser table against the
  upstream reference at the pinned `v2026.8.31` tag. Add the providers that
  arrived since the last refresh (Meta Model API, Nebius Token Factory, Ramp
  Router, Tencent TokenPlan) and the dashboard auth-gate variables; drop rows
  already covered by the provider table and its `values-*.yaml` examples
  (Fireworks, DeepInfra, Upstage) plus two low-signal overrides, keeping the
  table at its previous size. Correct the `HERMES_MAX_ITERATIONS` row: the
  upstream default is 500, not 90; 90 is the value this chart seeds as
  `config.agent.max_turns`. The Korean README twin gets the same table and its
  stale hard-coded image version.

### Other

- [#262](https://github.com/jyje/hermes-agent-helm/pull/262) [`dd360e4`](https://github.com/jyje/hermes-agent-helm/commit/dd360e4085b39726e6eed0fa774292fa6b9a73d2) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Update the default Hermes Agent image to v2026.8.31.

## 1.12.1

### Documentation

- [#254](https://github.com/jyje/hermes-agent-helm/pull/254) [`410781e`](https://github.com/jyje/hermes-agent-helm/commit/410781e2b4bdace2c949a8c35647813b9ed4d931) - Documentation(messaging): Slack link unfurl controls

  Document native and relay Slack configuration paths for suppressing outbound link and media previews.

## 1.12.0

### Other

- [#245](https://github.com/jyje/hermes-agent-helm/pull/245) [`252cfeb`](https://github.com/jyje/hermes-agent-helm/commit/252cfeb30d88aa379d917af298cad8289a5ce40a) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Update the default Hermes Agent image to v2026.8.27.

## 1.11.0

### Features

- [#232](https://github.com/jyje/hermes-agent-helm/pull/232) [`eaf4b63`](https://github.com/jyje/hermes-agent-helm/commit/eaf4b631477fb2303ddc956733ed0758c19bf40b) - Feature(values): Ship a CI-verified Pod Security Standards hardening profile

  Add `auth.deviceFlow.securityContext` and `team.sharedVolume.permissions.securityContext`
  so both non-default init containers can be overridden for a non-root or
  read-only-rootfs deployment, alongside the existing `podSecurityContext`/
  `securityContext`. Add `values-hardened.yaml`, a Pod Security Standards
  `restricted`-compliant overlay verified end-to-end in a CI kind cluster that
  enforces `restricted` admission: non-root and a read-only rootfs both work
  against the pinned image once `/run` and `/tmp` are writable+executable tmpfs
  mounts. Defaults are unchanged; existing installs are unaffected.

### Documentation

- [#227](https://github.com/jyje/hermes-agent-helm/pull/227) [`1e00502`](https://github.com/jyje/hermes-agent-helm/commit/1e005022ea311998042d532bb6cb5d7ae92e8730) - Documentation(chart): Align the chart tagline with the repo description

  Sync `Chart.yaml`'s description, the chart README (English and Korean), and
  the docs-site chart index pages to the same tagline the repo README and
  GitHub repo description already carry, so Artifact Hub stops showing the
  older framing.

- [#236](https://github.com/jyje/hermes-agent-helm/pull/236) [`838a7b3`](https://github.com/jyje/hermes-agent-helm/commit/838a7b302dc838736af0ec56e6562c553db2772b) - Documentation(docs): Add a Production Checklist to the repo README

  Add a "Production Checklist" table (English and Korean) covering Pod
  Security Standards, egress control, kernel isolation, secret management, and
  upgrade safety, each row pointing at what actually backs the claim (a CI
  scenario, or "documented only" where no automated check exists yet) instead
  of a bare `production-ready` label.

### Other

- [#240](https://github.com/jyje/hermes-agent-helm/pull/240) [`330835c`](https://github.com/jyje/hermes-agent-helm/commit/330835ccc022ef3028c3a7bfbf6076fd9aefc575) - thanks [@jyje-bot](https://github.com/apps/jyje-bot)! - Update the default Hermes Agent image to v2026.8.19.

## 1.10.0

### Minor Changes

- 63b4e09: Feature(values): Add an opt-in NetworkPolicy blocking the cloud metadata endpoint

  Add `networkPolicy.*` rendering a NetworkPolicy that denies all ingress by
  default, allows DNS to kube-system, and blocks RFC1918 plus the cloud
  metadata endpoint (169.254.0.0/16 and its IPv6 equivalent) on egress while
  still permitting public internet access. Off by default; existing installs
  are unaffected. Ships with a values-networkpolicy-litellm.yaml example that
  allowlists an in-cluster LiteLLM Service instead of opening all of RFC1918.

## 1.9.0

### Minor Changes

- 7e3caac: Feature(teams): Let config: override team mode's Discord defaults

  Team mode's config.yaml overlay (`group_sessions_per_user`,
  `discord.thread_require_mention`, `discord.history_backfill`,
  `discord.allow_mentions.*`) now only fills in a key the user hasn't already
  set under `config:`, matching how `discord.history_backfill_limit` already
  worked. Existing installs that never touched these keys render an identical
  config.yaml; anyone who wants different team-mode Discord behavior can now
  set it themselves.

### Patch Changes

- 3ee99df: Documentation(values): Add A2A (Agent-to-Agent) listener example

  Provide a copy-ready values overlay and README guidance for exposing
  Hermes' A2A listener through the chart's existing config.yaml passthrough
  and an explicit Service port.

## 1.8.0

### Minor Changes

- 71e8ed3: Update the default Hermes Agent image to v2026.8.18.

## 1.7.0

### Minor Changes

- c9a2c74: Update the default Hermes Agent image to v2026.8.16.2.
- 2917713: Update the default Hermes Agent image to v2026.8.16.

## 1.6.0

### Minor Changes

- 8d3b9a1: Dependency(image): Update BusyBox init image

  Update the shared-volume ownership init image and team examples to BusyBox 1.38.

- f8594ce: Feature(values): Expose runtimeClassName, extraContainers, and stop mounting the ServiceAccount token by default

  Add `runtimeClassName` for kernel-isolated runtimes (gVisor, Kata) and
  `extraContainers` for sidecars. Set `serviceAccount.automountServiceAccountToken`
  to `false` by default, since the agent never calls the Kubernetes API; this is a
  behaviour change on upgrade, previously Kubernetes applied its own default of
  `true`. Override with `serviceAccount.automountServiceAccountToken: true` if
  something inside the Pod deliberately needs the API.

- 23da5db: Feature(values): Model API server and webhook listeners

  Configure Hermes API server and webhook runtime listeners, then expose only the selected ports through the chart Service.

- 2e3e1a0: Feature(values): Route Ingress/HTTPRoute per listener (dashboard, apiServer, webhook)

  Route dashboard, API server, and webhook listeners to explicit Ingress paths or Gateway API HTTPRoute backends.

### Patch Changes

- 6496b8c: Documentation(automation): Explain how releases are tracked, signed, and verified

  Summarize upstream image tracking, signed release publication, and post-release
  verification in the README, and correct the CI guide to cover all six workflows
  and three kind test scenarios.

- b8caefc: Documentation(install): Put OCI installation first

  Present OCI as the recommended installation method and retain the Helm Repository as an alternative.

- 76f00d2: Documentation(docs): Refresh the README tagline

  Highlight Codex and Copilot account sign-in, agent teams, and the chart's lightweight defaults.

## 1.5.0

### Minor Changes

- a3b5e83: Update the default Hermes Agent image to v2026.8.13.
- 490b555: Feature(config): Seed SOUL.md alongside config.yaml

  Configure a persistent Hermes identity that the chart seeds into HERMES_HOME.

- 60fc84c: Feature(values): Startup probes and controller annotations

  Configure a startup probe and annotations on Deployment or StatefulSet resources.

### Patch Changes

- eef7b2c: Documentation(values): Add SOUL identity example

  Provide a ready-to-adapt values overlay for a durable Hermes identity and safe bootstrap preservation.

## 1.4.0

### Minor Changes

- 4e3ccfa: Feature(values): Allow paused GitOps bootstrap

  Allow `replicaCount: 0` to prepare chart resources before scaling the single-agent workload to one replica.

- efe35c8: Feature(team): Add chart-managed leader teams with a packaged shared roster skill

  Let one leader release render the packaged `SKILL.md` asset into a shared team skill ConfigMap and create an RWX knowledge PVC while ApplicationSet-managed members mount both read-only. Add role-aware validation, Discord loop brakes, same-message human acknowledgements, independent-review context isolation, concise team values, and structural CI coverage.

### Patch Changes

- c514528: Documentation(docs): Highlight chat-first credential bootstrap

  Explain the chart-managed gateway lifecycle and optional Discord-delivered device login for GitHub Copilot and OpenAI Codex.

- db90bf2: Fix(team): Restart every team Pod when the shared skill changes

  Roll leader and member workloads when the packaged roster skill changes so existing team releases load the updated handoff protocol after an upgrade.

## 1.3.0

### Minor Changes

- 3acce56: Feature(auth): Add OpenAI Codex device login

  Authenticate the built-in `openai-codex` provider through a Discord- or log-delivered device code and persist its refreshable credentials across restarts.

### Patch Changes

- e8a49c7: Documentation(docs): Replace em-dashes with colons or plain dashes

  Convert every em-dash in the chart README, the values examples, the JSON
  schema description, and the Helm and ArgoCD example manifests to a colon
  or a plain dash, so the documentation stays easy to type, grep, and read
  in a terminal. Wording and every configuration key are unchanged.

- 3acce56: Fix(runtime): Preserve the Hermes image entrypoint

  Keep the pinned image's s6 startup and volume ownership preparation while passing `gateway run` through the image entrypoint.

- 050b421: Documentation(docs): Reorganize documentation navigation

  Group chart, getting-started, advanced usage, contribution, and project information into a clearer documentation structure.

- 3acce56: Documentation(chart): Sync the Korean values reference

  Keep the English-only generated values table in the Korean chart README aligned with the complete current `values.yaml` reference.

## 1.2.0

### Minor Changes

- d69d814: Feature(chart): Buzz platform example

  Add values-nvidia-nim-and-buzz.yaml demonstrating the bundled Buzz
  (Nostr) platform adapter.

- 8f560dd: Update the default Hermes Agent image to v2026.8.3.

## 1.1.0

### Minor Changes

- 5f12f7e: Add a Starlight documentation portal with chart-scoped install, values overlay,
  example, and reference pages.
- 5f12f7e: Update the default Hermes Agent image to v2026.7.30.

## [1.0.0] - 2026-07-30

### Features

- ✨ feat(teams): orchestrate agents through Discord threads (#89) ([`9ab31f7`](https://github.com/jyje/hermes-agent-helm/commit/9ab31f7258446bb98216612343cff00722ce6802)) — @jyje

## [0.12.0] - 2026-07-23

### Features

- ✨ feat(providers): add an ArgoCD example for Upstage Solar Open 2 ([`43890ea`](https://github.com/jyje/hermes-agent-helm/commit/43890eab8cb6f2e3c89210a4797985cc516c8999)) — @jyje

## [0.11.0] - 2026-07-21

### Features

- ✨ feat(chart): add extraInitContainers extension point ([`278ef0f`](https://github.com/jyje/hermes-agent-helm/commit/278ef0feacfd4f439e9c40e8e4522c3cf4a0b655)) — @jyje
- ✨ feat(teams): automate leader task notifications ([`f3e2380`](https://github.com/jyje/hermes-agent-helm/commit/f3e23802def1ee7bec9939413e7cd1cb849c0c2e)) — @jyje
- ✨ feat(providers): add Fireworks, DeepInfra, and Upstage examples ([`b21fbd9`](https://github.com/jyje/hermes-agent-helm/commit/b21fbd98c9a79608dbe6879c9e25911f740eb3cd)) — @jyje
- ✨ feat(secrets): add Bitwarden Secrets Manager values example ([`80b6f09`](https://github.com/jyje/hermes-agent-helm/commit/80b6f09bbf5f4e84a5cfe6a968df892b0f33d71f)) — @jyje

### Documentation

- 📄 docs(teams): add field demo screenshots from a kind cluster ([`1c77fc2`](https://github.com/jyje/hermes-agent-helm/commit/1c77fc2eea9685d597c33c9958466b94524f5a27)) — @jyje
- 📄 docs(roadmap): define v1 messaging baseline ([`1a71d1b`](https://github.com/jyje/hermes-agent-helm/commit/1a71d1ba3a71b714ddda009ffc069d2e0902836e)) — @jyje
- 📄 docs(chart): document the config passthrough principle and add an FAQ ([`51056f3`](https://github.com/jyje/hermes-agent-helm/commit/51056f3a1e35e735a9b5bd8abe154f8035ee37a8)) — @jyje
- 📄 docs(chart): document unattended approvals config ([`3e37f0c`](https://github.com/jyje/hermes-agent-helm/commit/3e37f0c3fc23dba96325a27a1f04079690fb311a)) — @jyje
- 📄 docs(chart): note the multiplex-profiles alternative to multi-pod teams ([`42f8125`](https://github.com/jyje/hermes-agent-helm/commit/42f81254aa9c8239a8efabf1d6850e31f3bf93a7)) — @jyje
- 📄 docs(providers): add extra_headers example to the LiteLLM values file ([`504ff1d`](https://github.com/jyje/hermes-agent-helm/commit/504ff1de3bf274a1a4f3b6a3ea1def1f3bb7abca)) — @jyje
- 📄 docs(providers): note Vertex credential subprocess-stripping in the values example ([`000276f`](https://github.com/jyje/hermes-agent-helm/commit/000276f614a5ce5b98dad526a89a089beea4a52d)) — @jyje

## [0.10.0] - 2026-07-21

### Miscellaneous

- 🎨 style(pages): drop repo-level Releases badge, add shared badges to chart pages ([`137c50f`](https://github.com/jyje/hermes-agent-helm/commit/137c50f96c2b8d9c468a74e1abfd2c4d7278b0c3)) — @jyje
- 🎨 style(chart): move GitHub/License badges into the README's existing badge line ([`7758af5`](https://github.com/jyje/hermes-agent-helm/commit/7758af51e7ef55ecc9e6ad9ec4c5a716adc0d0b2)) — @jyje
- ⬆️ dep(image): bump hermes-agent image to v2026.7.20 (#64) ([`8fdaec7`](https://github.com/jyje/hermes-agent-helm/commit/8fdaec76e2c049abd5a30d01348127bc637a04b8)) — @jyje-bot[bot]

## [0.9.1] - 2026-07-08

### Features

- ✨ feat(ci): add GHCR download-count badge for repo and chart READMEs ([`b8d54d6`](https://github.com/jyje/hermes-agent-helm/commit/b8d54d62f797935a60a268ec0cf19df151d1fa36)) — @jyje

### Removed

- Chore(ci): remove temporary package-query debug workflow ([`ff1ac05`](https://github.com/jyje/hermes-agent-helm/commit/ff1ac05b6afa507b3732ab7615c6e310f232acdb)) — @jyje
- 🗑️ remove(ci): revert GHCR download-count badge (GraphQL Packages API is sunset) ([`75759d5`](https://github.com/jyje/hermes-agent-helm/commit/75759d58d7962c67ab98f27d5250e451d8e5bb82)) — @jyje

### Miscellaneous

- 🎨 style(chart): match chart README badges to the root README's flat style ([`f2f8456`](https://github.com/jyje/hermes-agent-helm/commit/f2f845689c1de286aaa54e658b55993aa1f144b9)) — @jyje

## [0.9.0] - 2026-07-08

### Features

- ✨ feat(examples): add a leader-orchestrated team deployment example ([`774e135`](https://github.com/jyje/hermes-agent-helm/commit/774e1357159f16425e4817424de44389246d17ed)) — @jyje

### Bug Fixes

- 🛠️ fix(skills/git-commit-helper): sync with latest canonical policy ([`25eaee0`](https://github.com/jyje/hermes-agent-helm/commit/25eaee0848da0328fe8d80a38004969920ef393b)) — @jyje
- 🛠️ fix(dependabot): add missing prefix-development for gitmoji convention ([`5e810d3`](https://github.com/jyje/hermes-agent-helm/commit/5e810d328517767f4951bca0a58d33b8ae56724a)) — @jyje
- 🛠️ fix(ci): drop the push trigger from validate-chart ([`1fd28dc`](https://github.com/jyje/hermes-agent-helm/commit/1fd28dc434140606d5a3ad654a0cc6ea51fc367f)) — @jyje

### Documentation

- 📄 docs(readme): add a contributing section with the contributor grid ([`34b0622`](https://github.com/jyje/hermes-agent-helm/commit/34b06226acbc69c9921cf4c9ac7cf39946347802)) — @jyje
- 📄 docs(teams): document leader-orchestrated teams and the git-backed wiki vault ([`93b4b97`](https://github.com/jyje/hermes-agent-helm/commit/93b4b972f9743e00b211f45be619369249964343)) — @jyje

### Miscellaneous

- ⬆️ dep(image): bump hermes-agent image to v2026.7.7.2 (#60) ([`a26137f`](https://github.com/jyje/hermes-agent-helm/commit/a26137f00ab320da0f4d70bc36406f5a60cffcfc)) — @jyje-bot[bot]

## [0.8.1] - 2026-07-02

### Bug Fixes

- Bug(changelog): credit only main's first-parent chain in git-cliff runs (#57) ([`2644f0d`](https://github.com/jyje/hermes-agent-helm/commit/2644f0d7fd0ac5e079edb61f9040a1d8f3b57d25)) — @jyje

### Documentation

- 📄 docs: add SECURITY.md and SECURITY-ko.md (#58) ([`656eb72`](https://github.com/jyje/hermes-agent-helm/commit/656eb728dfa95592750a8807b3a02172eb4985e2)) — @jyje

## [0.8.0] - 2026-07-02

### Features

- Feat(chart): expose terminationGracePeriodSeconds for the gateway drain window (#52) ([`5385946`](https://github.com/jyje/hermes-agent-helm/commit/5385946cee29e6bcb1434913179f478240752d0f)) — @jyje
- Feat(chart): add values-moa.yaml example for the Mixture-of-Agents provider (#53) ([`6065a2e`](https://github.com/jyje/hermes-agent-helm/commit/6065a2ead81ff5a93f5bf67ce1b01fb2a7efe861)) — @jyje

### Documentation

- Docs(chart): add ZAI_API_KEY to the curated env var table (#54) ([`7647a96`](https://github.com/jyje/hermes-agent-helm/commit/7647a96d07dd251c2cfd102c1e2f9abe2caf22dd)) — @jyje

## [0.7.0] - 2026-07-01

### Features

- ✨ feat(chart): add extraVolumes and extraVolumeMounts extension points ([`678c891`](https://github.com/jyje/hermes-agent-helm/commit/678c891ba419f73d5794c0a8eef9312f282562fd)) — @jyje
- ✨ feat(chart): add Google Vertex AI provider example ([`61d9d14`](https://github.com/jyje/hermes-agent-helm/commit/61d9d145283921ee3750cbaaeeec59ab8f03d460)) — @jyje

### Bug Fixes

- 🛠️ fix(ci): run functional tests when only appVersion changes ([`79bb307`](https://github.com/jyje/hermes-agent-helm/commit/79bb307bb69d6a8bfc4d02f9da34332178f4b9d0)) — @jyje

### Miscellaneous

- ⬆️ dep(image): bump hermes-agent image to v2026.7.1 (#40) ([`df71187`](https://github.com/jyje/hermes-agent-helm/commit/df71187484223a7601500b439d13f0606b206436)) — @jyje-bot[bot]

## [0.6.1] - 2026-07-01

### Bug Fixes

- 🐛 bug(changelog): credit plain Conventional Commits (no gitmoji) too ([`9c9d9aa`](https://github.com/jyje/hermes-agent-helm/commit/9c9d9aaf98f8c92d78adee5ca641557df0559dbb)) — @jyje
- 🐛 bug(ci): stop implying full CI passed in the Discord notice ([`6f37a2c`](https://github.com/jyje/hermes-agent-helm/commit/6f37a2c999d938d6c8c5e4eeb4f6d064be1db4ae)) — @jyje
- 🐛 bug(workflow/propose-release): drop redundant unreleased heading and stop false-crediting past PRs ([`ccb67a3`](https://github.com/jyje/hermes-agent-helm/commit/ccb67a3724dba1a2056cc927843416fd578c3f02)) — @jyje

### Documentation

- 📄 docs(ci): document the matrix test job and local script reuse ([`1127b60`](https://github.com/jyje/hermes-agent-helm/commit/1127b607dd7ba1fb7361698a6a8321c6c94b0751)) — @jyje
- 📄 docs(chart): link "Hermes Agent" to its upstream repo ([`672436d`](https://github.com/jyje/hermes-agent-helm/commit/672436da8b93dfb8cff912d2a24285a55c2c7697)) — @jyje
- 📄 docs(local-dev): note helm-docs verification after editing values.yaml ([`f9912c1`](https://github.com/jyje/hermes-agent-helm/commit/f9912c105ef89405ddb8a22df4530ca33db18cdc)) — @jyje

### Build

- 🔨 build(ci): rename the default scenario to message ([`ce41b5e`](https://github.com/jyje/hermes-agent-helm/commit/ce41b5ebe3dca648163eb304ee87e0b9d38695a9)) — @jyje

### Tests

- ✅ test(ci): run each validate-chart scenario on its own kind cluster ([`0db971a`](https://github.com/jyje/hermes-agent-helm/commit/0db971a041794c5584390a52d49db983e9f2dd41)) — @jyje

## [0.6.0] - 2026-06-30

### Features

- ✨ feat(ci): add post-release OCI signature verification workflow ([`88b8c09`](https://github.com/jyje/hermes-agent-helm/commit/88b8c09ce07bc0751eb0260a9a298fd0933d0e21)) — @jyje
- Feat: add support for existingClaim in persistence configuration (#37) ([`e376ae5`](https://github.com/jyje/hermes-agent-helm/commit/e376ae599f17bc5071bc46bdce887555dd98fad8)) — @Djiit

### Bug Fixes

- 🐛 bug(ci): pass the chat round-trip prompt via -q, not as a positional arg ([`d8e0092`](https://github.com/jyje/hermes-agent-helm/commit/d8e009202c5457cae16e4edc75a60d712247ad3d)) — @jyje

### Documentation

- 📄 docs(changelog): add v0.5.7 entry and backfill note for v0.4.2 ([`62e8809`](https://github.com/jyje/hermes-agent-helm/commit/62e88095a20173a46c38a27b9211f130d6057ae1)) — @jyje
- 📄 docs(contributing): add local development environment guide ([`9610f55`](https://github.com/jyje/hermes-agent-helm/commit/9610f55768418cad8620adb9a5187433d7155b3b)) — @jyje
- 📄 docs: add DevOps roadmap ([`94c68b3`](https://github.com/jyje/hermes-agent-helm/commit/94c68b3e45ffe77d3db6b821ba8633bfb8c174a5)) — @jyje
- 📄 docs(chart): sync README template with the two example value rows ([`ac1216f`](https://github.com/jyje/hermes-agent-helm/commit/ac1216f1d1b4250a881a200b83b8ceaea32bf6f3)) — @jyje
- 📄 docs(ci): add docs/ci.md and link it from CONTRIBUTING ([`889f7e2`](https://github.com/jyje/hermes-agent-helm/commit/889f7e2f6f8d749baf7cd3ad4a405b52c85ac531)) — @jyje

### Tests

- ✅ test(ci): run validate-chart scenarios in parallel with per-scenario timeouts ([`4145df8`](https://github.com/jyje/hermes-agent-helm/commit/4145df8247a53388e45bf44b0bef852f8c3b79cb)) — @jyje
- ✅ test(ci): add comprehensive checks to the post-release verify job ([`1d22eb3`](https://github.com/jyje/hermes-agent-helm/commit/1d22eb39e7ac1152a7d2f7bf9b59b3003e592074)) — @jyje

## [0.5.7] - 2026-06-29

### Documentation

- 📄 docs(chart): add Agent team section to chart README (EN + KO) ([`314ede4`](https://github.com/jyje/hermes-agent-helm/commit/314ede4d4b9197c3618515a73e4bff2af0720f03)) — @jyje

## [0.5.6] - 2026-06-29

### Bug Fixes

- 🐛 bug(pages): fix banner image distortion on narrow screens ([`1331318`](https://github.com/jyje/hermes-agent-helm/commit/1331318228f0f37c0968f909c8cebac99e77dbad)) — @jyje

## [0.5.5] - 2026-06-28

### Bug Fixes

- 🐛 bug(pages): rewrite relative links to absolute github urls in chart page ([`262cf80`](https://github.com/jyje/hermes-agent-helm/commit/262cf80f9fc6fc61d02cb7b70a84b745c78ae895)) — @jyje

### Miscellaneous

- 🎨 style(pages): fix light theme and set background to #f4f4f4 ([`e79a472`](https://github.com/jyje/hermes-agent-helm/commit/e79a472a28fecc6cd4001897be5b5cd38f211f0c)) — @jyje
- 🎨 style(readme): update banner image to 1000×500 optimized version ([`341885c`](https://github.com/jyje/hermes-agent-helm/commit/341885c9564440779f95596dc76e4a72e2810d35)) — @jyje
- 🎨 style(pages): switch to github-markdown-light.css to force light theme ([`c0edce8`](https://github.com/jyje/hermes-agent-helm/commit/c0edce8b8bb244762dbf40143d3364f6b8fc5b4a)) — @jyje
- 🎨 style(pages): override markdown-body background to #f4f4f4 ([`6217e73`](https://github.com/jyje/hermes-agent-helm/commit/6217e7315fe0b30569cd5b36bc999be1d8124a01)) — @jyje
- 🎨 style(pages): update page title and og:title to include product name ([`1e4b653`](https://github.com/jyje/hermes-agent-helm/commit/1e4b65311228e84a3390ca4130bf1fea6c36fde5)) — @jyje

## [0.5.4] - 2026-06-28

### Miscellaneous

- 🔧 chore(readme): use raw.githubusercontent.com absolute url for banner image ([`a284745`](https://github.com/jyje/hermes-agent-helm/commit/a284745264533f13e1306be3ba1aca194b0fc03a)) — @jyje
- 🎨 style(pages): add banner image to helm repo index page ([`36e7508`](https://github.com/jyje/hermes-agent-helm/commit/36e750829574e52fb810a4d440c77045b86bfe27)) — @jyje
- 🎨 style(readme): define banner image by height (240px) instead of width ([`362e32e`](https://github.com/jyje/hermes-agent-helm/commit/362e32e06d7c3b2caebf10944eeca1a23e606586)) — @jyje
- 🔧 chore(ci): rename app-id to client-id in create-github-app-token steps ([`c233f59`](https://github.com/jyje/hermes-agent-helm/commit/c233f597da9015f96e72956800d8318ae210ce7b)) — @jyje

## [0.5.3] - 2026-06-28

### Documentation

- 📄 docs(chart): add GitHub Copilot to the provider table ([`8e2ffe1`](https://github.com/jyje/hermes-agent-helm/commit/8e2ffe11fc00742cc666a1218e9eeaf8bea6e0c6)) — @jyje

### Miscellaneous

- 🎨 style(readme): replace Helm boat logo with Kubernetes icon ([`affe113`](https://github.com/jyje/hermes-agent-helm/commit/affe113b16b2e250f6394c28f4f08461f27867ed)) — @jyje
- 🎨 style(readme): vertically center the + sign between logos using a table ([`a2d410e`](https://github.com/jyje/hermes-agent-helm/commit/a2d410ea1eadbf6f215d536e11bbc821d0f98459)) — @jyje
- 🎨 style(readme): replace ➕ with enlarged × sign ([`cfe2e32`](https://github.com/jyje/hermes-agent-helm/commit/cfe2e325fa499462f3235f017353efa13f8e4271)) — @jyje
- 🎨 style(readme): replace kubernetes logo svg with png for github rendering ([`f262e12`](https://github.com/jyje/hermes-agent-helm/commit/f262e1233c55864282f483f75bd9dd5a5865eac7)) — @jyje
- 🎨 style(readme): remove table wrapper, use inline img align for logo row ([`609dd0c`](https://github.com/jyje/hermes-agent-helm/commit/609dd0c54aaca3dee06e887cf3206bb181b2e485)) — @jyje
- 🎨 style(readme): increase × font size to max html size (7) ([`1566a37`](https://github.com/jyje/hermes-agent-helm/commit/1566a3705667fe8fa4218693c9de34192576ef63)) — @jyje
- 🎨 style(readme): replace inline logo html with single banner image ([`9422c46`](https://github.com/jyje/hermes-agent-helm/commit/9422c4670335e80bc7f0c63fd66e4a14eecf3bc5)) — @jyje

## [0.5.2] - 2026-06-28

### Features

- ✨ feat(examples): add a collaborating-agent pair deployment example ([`1913c80`](https://github.com/jyje/hermes-agent-helm/commit/1913c801d75c8e0fdf095660eb90ec69a0b0c8c6)) — @jyje

### Documentation

- 📄 docs(collaboration): add the multi-agent collaboration guide ([`56b9249`](https://github.com/jyje/hermes-agent-helm/commit/56b92493b24a49b5913b7fe5a82876bffd8c37ba)) — @jyje
- 📄 docs(collaboration): link the guide from teams docs and READMEs ([`8917671`](https://github.com/jyje/hermes-agent-helm/commit/8917671cd788332f1683abc08a2ade96857cb131)) — @jyje
- 📄 docs(readme): add TL;DR section and surface collaboration links at the top ([`26bdabc`](https://github.com/jyje/hermes-agent-helm/commit/26bdabc6ca3627501e3d872d6efa5e775e389286)) — @jyje
- 📄 docs(chart): add agent team entry to TL;DR section ([`e8b6977`](https://github.com/jyje/hermes-agent-helm/commit/e8b6977d5e70e9814d33d321091bf472c79a2144)) — @jyje

### Miscellaneous

- ⬆️ dep(workflow): bump action deps and correct Python init-container to 3.13-slim ([`303d345`](https://github.com/jyje/hermes-agent-helm/commit/303d345b53d1aaa8c453caf84d37414ea5bc43b1)) — @jyje

## [0.5.1] - 2026-06-27

### Features

- ✨ feat(release): show AppVersion in release notes, AI-review upstream bumps ([`52d3aac`](https://github.com/jyje/hermes-agent-helm/commit/52d3aac1c1e3a3e45e445f6f23d267fa0bac4a83)) — @jyje
- ✨ feat(release): split image-bump into parallel PR + AI issue-filing jobs ([`7845a73`](https://github.com/jyje/hermes-agent-helm/commit/7845a7338e6649e00618dca5585176e21ce87651)) — @jyje
- ✨ feat(chart): add OAuth device-flow login init container (#23) ([`09f11d4`](https://github.com/jyje/hermes-agent-helm/commit/09f11d4d15a520ee85bb24987c034f68dbbf7a1c)) — @jyje

### Bug Fixes

- 🛠️ fix(release): adopt a dedicated 🚀 release type for the release PR title ([`3195301`](https://github.com/jyje/hermes-agent-helm/commit/319530142ead99cae19b9a0770cd7879e758a9b6)) — @jyje
- 🛠️ fix(release): raise the image-bump advisor's NIM timeout to 300s ([`eceb1ad`](https://github.com/jyje/hermes-agent-helm/commit/eceb1ad1038c38fe011ecae4b76c73b0b16156c4)) — @jyje
- 🛠️ fix(release): stream the image-bump advisor's NIM call ([`2cda2d0`](https://github.com/jyje/hermes-agent-helm/commit/2cda2d02e3b1c0f668b731f795dae77a2679d432)) — @jyje
- 🛠️ fix(release): authenticate cosign to ghcr before signing (#25) ([`4dec2e6`](https://github.com/jyje/hermes-agent-helm/commit/4dec2e68beb16013c0d496f665ea91a9b3bc0b1f)) — @jyje

### Build

- 🔨 build(release): add one-off test workflow for the image-bump advisor ([`e506bc5`](https://github.com/jyje/hermes-agent-helm/commit/e506bc57237bff2f9b405b6962bafac1038a2ec7)) — @jyje

### Removed

- 🗑️ remove(release): drop the one-off image-bump advisor test workflow ([`0b1d419`](https://github.com/jyje/hermes-agent-helm/commit/0b1d419ecf1cabbcde86dceff894d25cb9699fbe)) — @jyje

### Miscellaneous

- 🎨 style(workflow): add a clock emoji to cron-fetch-image's display name ([`7116965`](https://github.com/jyje/hermes-agent-helm/commit/71169657ed162b36017802429c9bc47fb5628744)) — @jyje

## [0.4.2] - 2026-06-21

### Features

- ✨ feat(release): sign published charts with cosign (keyless) ([`bd133be`](https://github.com/jyje/hermes-agent-helm/commit/bd133be6e0ebb5f6269ba63dc666f2a282fcb551)) — @jyje

### Bug Fixes

- 🛠️ fix(release): log in to ghcr before signing in the backfill workflow ([`9b893f8`](https://github.com/jyje/hermes-agent-helm/commit/9b893f8554df38202856593196f7b9cc92fe9a9d)) — @jyje

### Build

- 🔨 build(release): add one-off cosign backfill workflow ([`fb1d002`](https://github.com/jyje/hermes-agent-helm/commit/fb1d002c1ab3ab18d59af5ff0cb73e17ff27c646)) — @jyje

### Removed

- 🗑️ remove(release): drop the one-off cosign backfill workflow ([`a4240f7`](https://github.com/jyje/hermes-agent-helm/commit/a4240f703479e1a0c37f21a95e73568bc5835c95)) — @jyje

## [0.4.1] - 2026-06-21

### Features

- ✨ feat(chart): add values.schema.json for upfront values validation ([`7722e44`](https://github.com/jyje/hermes-agent-helm/commit/7722e444441f5a7702ccd4cd89db0f4195b3c47f)) — @jyje

### Bug Fixes

- 🛠️ fix(release): quote artifacthub.io/changes entries to satisfy Artifact Hub ([`809e00f`](https://github.com/jyje/hermes-agent-helm/commit/809e00f2018ad3103c33090477ac0512b54c6db4)) — @jyje
- 🛠️ fix(release): keep the Korean chart README's version in sync too ([`07944be`](https://github.com/jyje/hermes-agent-helm/commit/07944be61bc658901e198b663197a1e1f3e5363d)) — @jyje

### Documentation

- 📄 docs: add Artifact Hub badge to the project README ([`fc951f0`](https://github.com/jyje/hermes-agent-helm/commit/fc951f02705ea45423566172f15f214afd90d679)) — @jyje
- 📄 docs(chart): add a TL;DR install block to the top of the chart README ([`d99e531`](https://github.com/jyje/hermes-agent-helm/commit/d99e531111ebb09f8f7b78a332918a16d9fa96e0)) — @jyje
- 📄 docs(chart): move quick-start content above, details below ([`8db8327`](https://github.com/jyje/hermes-agent-helm/commit/8db8327b95b8fd1b068bc4b81d40517d8536b9bd)) — @jyje

## [0.4.0] - 2026-06-20

### Features

- ✨ feat(skills): add hermes-agent-env-rule ([`1744dd1`](https://github.com/jyje/hermes-agent-helm/commit/1744dd1e3dcf92581d11fb28e27f1bdebd506e5e)) — @jyje
- ✨ feat(ci): tag dependabot commits with a dedicated bot prefix ([`52e9541`](https://github.com/jyje/hermes-agent-helm/commit/52e9541fdfbfc6ac1a9da48c98a11be893ff57a1)) — @jyje
- ✨ feat(ci): authenticate bot PRs via a GitHub App to skip approval gate ([`20dea61`](https://github.com/jyje/hermes-agent-helm/commit/20dea6169f8a35e5e3cb9886c2e8f1b0624aa8cc)) — @jyje

### Documentation

- 📄 docs(chart): add Environment variables section to README ([`afa9d7a`](https://github.com/jyje/hermes-agent-helm/commit/afa9d7a7f4b2dd617216bd3f0876942de4b0aab5)) — @jyje
- 📄 docs(chart): add Korean translation of the chart README ([`830ab12`](https://github.com/jyje/hermes-agent-helm/commit/830ab128a184b6590273ad044fb2b3b3438e35d3)) — @jyje

### Miscellaneous

- Chore(deps): bump actions/checkout from 6 to 7 ([`de41fd0`](https://github.com/jyje/hermes-agent-helm/commit/de41fd0f5a19334833a84bfeeeda5280ac98dc67)) — @dependabot[bot]

## [0.3.1] - 2026-06-20

### Features

- ✨ feat(pages): render chart cards with version, description, and icon ([`a5a4da3`](https://github.com/jyje/hermes-agent-helm/commit/a5a4da31595c6121e6209dee0829b862d17e2150)) — @jyje

### Bug Fixes

- Fix(ci): skip non-chart placeholder dirs in release-chart docs build ([`9c1af95`](https://github.com/jyje/hermes-agent-helm/commit/9c1af95b030517b1d6c7de66890db92c7ae8b6b5)) — @jyje
- Fix(ci): always run release/next branch cleanup even if a prior step fails ([`bafee9f`](https://github.com/jyje/hermes-agent-helm/commit/bafee9f4f018c90757f78c7d1c2c0b0dd0a5bad5)) — @jyje
- 🛠️ fix(pages): correct YAML indentation in release-chart docs build step ([`564680c`](https://github.com/jyje/hermes-agent-helm/commit/564680cd96edaabeea57fdb033437bb1af081dc5)) — @jyje

### Miscellaneous

- 🎨 style(pages): give index and chart docs pages their own visual identity ([`c717ffe`](https://github.com/jyje/hermes-agent-helm/commit/c717ffe1e37ffbfcab73344140c8b589cf4b1691)) — @jyje
- 🎨 style(chart): move Description column before Default in values table ([`1862dd9`](https://github.com/jyje/hermes-agent-helm/commit/1862dd9d963bc8b35dc41b4dc827e2794ea0ffc7)) — @jyje
- 🔧 chore(skills): add .agents symlink for cross-agent skill discovery ([`d305285`](https://github.com/jyje/hermes-agent-helm/commit/d30528572c120bfd06ae3504beb9f4b7d38d51e1)) — @jyje

## [0.3.0] - 2026-06-20

### Features

- ✨ feat(chart): run test job automatically as ArgoCD PostSync hook ([`17097da`](https://github.com/jyje/hermes-agent-helm/commit/17097dab9a3f459c9ca3346c8801bc80633e783a)) — @jyje

### Documentation

- 📄 docs(readme): document team scaling via ArgoCD ApplicationSet and add roadmap ([`34f30bd`](https://github.com/jyje/hermes-agent-helm/commit/34f30bdcdf25495ff02ffd9a448dae3766e86e7e)) — @jyje

### Miscellaneous

- 🎨 style(chart): add centered logo header and rename chart README title ([`96a210b`](https://github.com/jyje/hermes-agent-helm/commit/96a210b2ffd77348425dfdfb6ccfef4e0e086c2b)) — @jyje
- ⬆️ dep(image): bump hermes-agent image to v2026.6.19 ([`71705be`](https://github.com/jyje/hermes-agent-helm/commit/71705be2750b6764444902161cea83d3a0d269f2)) — @github-actions[bot]

## [0.2.0] - 2026-06-15

### Features

- ✨ feat(release): prepend chart description to release notes ([`1826b0e`](https://github.com/jyje/hermes-agent-helm/commit/1826b0ec9208370479663da79096d1fda57b85f9)) — @jyje
- ✨ feat(ci): add cron-fetch-image to track upstream hermes-agent image ([`88558e6`](https://github.com/jyje/hermes-agent-helm/commit/88558e65ad3489485c99c48375fe92a3b70ad15a)) — @jyje
- ✨ feat(ci): notify Discord on healthy chart CI via hermes send (#12) ([`c204909`](https://github.com/jyje/hermes-agent-helm/commit/c2049090e9998e91d6bf29d2748194333b3024f8)) — @jyje
- ✨ feat(chart): add Ingress support and expand values/ArgoCD examples (#13) ([`38f22d8`](https://github.com/jyje/hermes-agent-helm/commit/38f22d85ecff4d6651cececbd1a862d25885d512)) — @jyje

### Documentation

- 📄 docs(chart): refresh chart description to reflect current overview ([`3d2b61d`](https://github.com/jyje/hermes-agent-helm/commit/3d2b61d573fab7b6e86032054313d5e093eae9fa)) — @jyje
- 📄 docs: update README to unify description of Hermes Agent Helm chart ([`f615749`](https://github.com/jyje/hermes-agent-helm/commit/f6157491ab83ef460f8a1de1ca63cfa4418726e1)) — @jyje
- 📄 docs(chart): prepend repo tagline to chart description ([`6f071b7`](https://github.com/jyje/hermes-agent-helm/commit/6f071b72354efce90469366d7ccfe5dc753acd76)) — @jyje

### Miscellaneous

- 🔧 chore(changelog): consolidate v0.0.1-v0.1.0 history into v0.1.1 ([`a33a14b`](https://github.com/jyje/hermes-agent-helm/commit/a33a14b5466e1b07820e56f24a3f784a8162648d)) — @jyje

## [0.1.1] - 2026-06-14

### Initial Release

- 🎉 init: setup project and ci ([`62d764b`](https://github.com/jyje/hermes-agent-helm/commit/62d764b8548ed2415474483023abe995a7cbf6d2)) — @jyje

### Features

- ✨ feat(chart): allow choosing StatefulSet or Deployment via controller.type ([`8db240b`](https://github.com/jyje/hermes-agent-helm/commit/8db240b47ec6d733ec4111eac00c467f9c2021f7)) — @jyje
- ✨ feat(chart): default to Deployment controller and add extraResources for GitOps secrets ([`7be636b`](https://github.com/jyje/hermes-agent-helm/commit/7be636b30909a313de89c8da9cc82e043b5effa2)) — @jyje
- ✨ feat(ci): add a model pool for the chat round-trip test and fix slow helm test ([`254712e`](https://github.com/jyje/hermes-agent-helm/commit/254712e4669cb59d2e19eabe3ab1e30f9f7bf98b)) — @jyje
- ✨ feat(ci): add AI-assisted release-proposal pipeline ([`486293c`](https://github.com/jyje/hermes-agent-helm/commit/486293c4d09b080fedcd0578a0f1e9f2931441c4)) — @jyje
- ✨ feat(ci): support explicit version override in release proposal ([`72f2b5f`](https://github.com/jyje/hermes-agent-helm/commit/72f2b5ffe826b3a46203e4de7d8a9f7c5c55d956)) — @jyje
- ✨ feat(ci): credit each changelog entry to its commit author ([`62ef69c`](https://github.com/jyje/hermes-agent-helm/commit/62ef69c642e4cad4f169eb06006f0427b77955d4)) — @jyje
- ✨ feat(dependabot): add configuration for automated dependency updates (gha, helm) ([`c13812f`](https://github.com/jyje/hermes-agent-helm/commit/c13812f1b00b2ea9c851d6ec356218c27f5db3c5)) — @jyje
- ✨ feat(release): publish chart to GitHub Pages as a classic Helm repo ([`1d25c80`](https://github.com/jyje/hermes-agent-helm/commit/1d25c8069948e7bc78e9074cfdfc142ca3631b16)) — @jyje
- ✨ feat(pages): generate per-chart docs pages for GitHub Pages ([`4611de2`](https://github.com/jyje/hermes-agent-helm/commit/4611de25f0bec8f0b7eddf2da3ab14464e4f2a72)) — @jyje
- ✨ feat(skills): add release-flow ([`921794a`](https://github.com/jyje/hermes-agent-helm/commit/921794a080703916a715197abef3156ef459e47e)) — @jyje
- ✨ feat(release): AI-propose artifacthub.io/changes entries ([`5ec3644`](https://github.com/jyje/hermes-agent-helm/commit/5ec3644fa3125c1ab213fb1c6a915b0b1e02dcda)) — @jyje
- ✨ feat(ci): add /rescan PR command and rename event- to command- prefix ([`f596803`](https://github.com/jyje/hermes-agent-helm/commit/f5968031ea28722c16e6087deaa4b183e04d0f05)) — @jyje
- ✨ feat(release): name GitHub Releases after the chart, not the repo ([`97c1f89`](https://github.com/jyje/hermes-agent-helm/commit/97c1f89e28aaf45f3f5dd45494532fcc0378e7ac)) — @jyje
- ✨ feat(release): add install/changelog/contributors release notes template ([`4f07f8c`](https://github.com/jyje/hermes-agent-helm/commit/4f07f8cf6d009bc7b608f28d8d1c1b68e1eb5d1a)) — @jyje
- ✨ feat(workflow): update rescan-changes name to use a lightning bolt emoji ([`2059ef2`](https://github.com/jyje/hermes-agent-helm/commit/2059ef245e5773eb5c28f387a973cb10b0f1bb5f)) — @jyje

### Bug Fixes

- 🛠️ fix(ci): force-kill hermes doctor on timeout and simplify round-trip prompt ([`cd1ebcc`](https://github.com/jyje/hermes-agent-helm/commit/cd1ebccee9da949664e72839a5e9478d8a5cc8b4)) — @jyje
- 🛠️ fix(ci): only run helm CI on chart or workflow changes ([`99220b1`](https://github.com/jyje/hermes-agent-helm/commit/99220b1ad9dbf20567cda560c5e7950189f64510)) — @jyje
- 🛠️ fix(ci): switch chat round-trip test from Gemini to NVIDIA NIM ([`048c71d`](https://github.com/jyje/hermes-agent-helm/commit/048c71dee39da1844b120a2b5d2dbdec818badd2)) — @jyje
- 🛠️ fix(ci): run the chart test Job directly instead of via helm test ([`7dc8eec`](https://github.com/jyje/hermes-agent-helm/commit/7dc8eec193ddd2ed9e815b29c4ae6776bfe49aa0)) — @jyje
- 🛠️ fix(ci): avoid duplicate auth header in propose-release PR step ([`b1674d2`](https://github.com/jyje/hermes-agent-helm/commit/b1674d25ce201b1451c2030276c4b4501c7dc84f)) — @jyje
- 🛠️ fix(ci): regenerate chart docs in the release proposal ([`d6ebf6f`](https://github.com/jyje/hermes-agent-helm/commit/d6ebf6f366984d3986f2ebb64989d61a99058549)) — @jyje
- 🛠️ fix(ci): harden NIM advisor against null content and any error ([`e40ce46`](https://github.com/jyje/hermes-agent-helm/commit/e40ce46c3e857b9731af2057bc72ec4440b2c6ae)) — @jyje
- 🛠️ fix(readme): reorder logos in README for improved visibility ([`f52fb4b`](https://github.com/jyje/hermes-agent-helm/commit/f52fb4bd580c896f543c626987f70203daf36e04)) — @jyje
- 🛠️ fix(release): add instructions for merging release proposals ([`453450b`](https://github.com/jyje/hermes-agent-helm/commit/453450bb8464259facf762ba5a0609c8a7292170)) — @jyje
- 🛠️ fix(release): remove workflow_dispatch trigger ([`d877004`](https://github.com/jyje/hermes-agent-helm/commit/d8770049e5a36a7aa39cb88759075996d6a3cbe7)) — @jyje
- 🛠️ fix(release): correct OCI artifact path to ghcr.io/jyje/hermes-agent-helm/hermes-agent ([`76cf8e4`](https://github.com/jyje/hermes-agent-helm/commit/76cf8e4925f46de2a807a62ba48fb080b146e34f)) — @jyje
- 🛠️ fix(release): increase NIM max_tokens budget for reasoning models ([`556c687`](https://github.com/jyje/hermes-agent-helm/commit/556c687ade6fb9d0d620d4cc4bbd7e27e8f71ee7)) — @jyje

### Refactor

- ♻️ refactor(chart): rename hermes-agent chart to hermes-agent-helm ([`27d01e4`](https://github.com/jyje/hermes-agent-helm/commit/27d01e4c8a7b1f71890a93590048e109f4e8d95f)) — @jyje
- ♻️ refactor(chart): rename chart to hermes-agent, reset version to 0.0.1 ([`0dd89ef`](https://github.com/jyje/hermes-agent-helm/commit/0dd89efe3e66a34f78f90fc3c023f24de2f06014)) — @jyje
- ♻️ refactor(ci): rename YAML file, fix dependabot settings ([`610046c`](https://github.com/jyje/hermes-agent-helm/commit/610046c789e21a7471069b718c797c28aff82c3f)) — @jyje
- ♻️ refactor(ci): rename workflows for clearer roles and kebab-case filenames ([`bf1c8d4`](https://github.com/jyje/hermes-agent-helm/commit/bf1c8d4c82754677a3dc4c1d7cbb8f1b21e776b6)) — @jyje
- ♻️ refactor(release): drop duplicate Contributors section from release notes ([`a1b174d`](https://github.com/jyje/hermes-agent-helm/commit/a1b174d73c0e12175e83c244c4e3c83071d8f5b3)) — @jyje
- ♻️ refactor(ci): rebuild /version as a propose-release re-dispatch with a pinned version ([`b53fbe7`](https://github.com/jyje/hermes-agent-helm/commit/b53fbe7d3add87e8fa1ffd1d6c8110816bfc4809)) — @jyje

### Documentation

- 📄 docs(chart): document upgrade path across a chart rename ([`cee164c`](https://github.com/jyje/hermes-agent-helm/commit/cee164c6ca34a8ff5996fde406d6c345f4a3d9ff)) — @jyje
- 📄 docs(readme): revamp READMEs, add brand logo and messenger/provider examples ([`0183005`](https://github.com/jyje/hermes-agent-helm/commit/01830056ce4244c0d30bb2dbaeb6bdc2b6584025)) — @jyje
- 📄 docs(readme): lead with the Helm repo install and default to latest ([`800054f`](https://github.com/jyje/hermes-agent-helm/commit/800054f3f8fdba3ea4f84c0e12cf75028c88b51c)) — @jyje

### Build

- 🔨 build(changelog): fix git-cliff parsing for gitmoji commit messages and generate CHANGELOG.md ([`1aeb9ca`](https://github.com/jyje/hermes-agent-helm/commit/1aeb9ca4dcd3d74d9be05a36b5e83df9fbd6be46)) — @jyje

### Miscellaneous

- 🔧 chore(ci): add debug output for the helm test job-discovery loop ([`da80da0`](https://github.com/jyje/hermes-agent-helm/commit/da80da0e3760b7b76c1e7fc9957e76ad3108acca)) — @jyje
- 🔧 chore(ci): bump checkout/setup-helm to node24-based versions ([`f034208`](https://github.com/jyje/hermes-agent-helm/commit/f034208568c5e6248660cecb65a9dbc27fb2d553)) — @jyje
- 🔧 chore(ci): make changelog entries title + commit link only ([`f656ada`](https://github.com/jyje/hermes-agent-helm/commit/f656ada2cc1b57a2162b3fa546527265a6028b9f)) — @jyje
- 🔧 chore(ci): move all runners to ubuntu-26.04-arm ([`95e0484`](https://github.com/jyje/hermes-agent-helm/commit/95e04849567832bbd2dcdcaca5df58919b792729)) — @jyje
- 🔧 chore(ci): add emoji to release proposal, dynamic release name, branch cleanup ([`84ca116`](https://github.com/jyje/hermes-agent-helm/commit/84ca11636f6521d1699aaa6437ece567c5ce2be4)) — @jyje
- Chore(deps): bump softprops/action-gh-release from 2 to 3 ([`10b27ff`](https://github.com/jyje/hermes-agent-helm/commit/10b27ff5e28aa2ab378345004c7b6eee22fd3443)) — @dependabot[bot]
- Chore(deps): bump azure/setup-helm from 4 to 5 ([`995a39a`](https://github.com/jyje/hermes-agent-helm/commit/995a39aaf2cba77ec7c5165992ecd88e362cca7d)) — @dependabot[bot]
- Chore(deps): bump actions/checkout from 4 to 6 ([`8945f28`](https://github.com/jyje/hermes-agent-helm/commit/8945f28104b676ff478ae7830beed4be8ee656a7)) — @dependabot[bot]
- Chore(deps): bump actions/github-script from 7 to 9 ([`2b6f700`](https://github.com/jyje/hermes-agent-helm/commit/2b6f700f227a5c02c1da4c60b86c4d0908ae88de)) — @dependabot[bot]
- Chore(deps): bump peter-evans/create-pull-request from 6 to 8 ([`2863bb2`](https://github.com/jyje/hermes-agent-helm/commit/2863bb2fbd39a863242b5ba456c4b7a17b3c4299)) — @dependabot[bot]
- 🎨 style(ci): add ⚡ emoji to version-comment workflow display name ([`e5573a2`](https://github.com/jyje/hermes-agent-helm/commit/e5573a222a8cdfcfd4de5e7942139ad1a9aa14f0)) — @jyje
- 🔧 chore(ci): skip the kind round-trip test on version-only changes ([`766f565`](https://github.com/jyje/hermes-agent-helm/commit/766f56519fe5b273b11abd741f04288b4b8821fc)) — @jyje
- 🎨 style(pages): unify theme between the index and chart docs pages ([`ff2a224`](https://github.com/jyje/hermes-agent-helm/commit/ff2a224c7c282f61a86093803edeb1e1e6718214)) — @jyje
- 🔧 chore(scripts): add .gitignore for Python cache ([`c8e5ae4`](https://github.com/jyje/hermes-agent-helm/commit/c8e5ae482fa9fbb2fe695f0ec0162ddbca7af75c)) — @jyje
