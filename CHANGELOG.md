# Changelog

Every plainspoken release, newest first. Before 1.0, versions follow semantic versioning with a minor release for
new features and a patch release for fixes. release-please writes each entry from the commit messages; the plain
"In short" lines were added by hand, and so were the corrections where a commit only referred to an issue
but the entry said it closed it.

## [0.14.0](https://github.com/littlebearapps/plainspoken/compare/v0.13.0...v0.14.0) (2026-12-24)


### Features

* **check:** an allow marker for rule 1 keeps the em dashes on its own line ([#242](https://github.com/littlebearapps/plainspoken/issues/242)) ([#260](https://github.com/littlebearapps/plainspoken/issues/260)) ([85f5a2a](https://github.com/littlebearapps/plainspoken/commit/85f5a2a7a3b0bdcbb2d1b8de3a900573a061dda2))
* **check:** carry a JR accept across a fix that didn't touch its evidence ([#188](https://github.com/littlebearapps/plainspoken/issues/188)) ([#261](https://github.com/littlebearapps/plainspoken/issues/261)) ([8a7804c](https://github.com/littlebearapps/plainspoken/commit/8a7804c88ee904b28fe41c55da6da2493df1abdc))
* **check:** judge-input --write saves each judge's line, so a judge's prompt names a file ([#205](https://github.com/littlebearapps/plainspoken/issues/205)) ([#249](https://github.com/littlebearapps/plainspoken/issues/249)) ([50ee3ef](https://github.com/littlebearapps/plainspoken/commit/50ee3ef6826cc78e853b185c59cb5ee20f817f6e))
* **check:** mark a judge's late find on text no fix changed as pre-existing, so its fix pass is free ([#200](https://github.com/littlebearapps/plainspoken/issues/200)) ([#253](https://github.com/littlebearapps/plainspoken/issues/253)) ([2a0b248](https://github.com/littlebearapps/plainspoken/commit/2a0b248286481e1ec04b5861d033ec9be734d5d8))
* **check:** skip the four judges after a fix that only joins or splits two sentences, once a run ([#188](https://github.com/littlebearapps/plainspoken/issues/188)) ([#256](https://github.com/littlebearapps/plainspoken/issues/256)) ([4e25d05](https://github.com/littlebearapps/plainspoken/commit/4e25d05726a9ddfdf70cefde3bafe212645f0ff5))
* **config:** read [document] from the project config, with the profile as the fallback ([#208](https://github.com/littlebearapps/plainspoken/issues/208)) ([#267](https://github.com/littlebearapps/plainspoken/issues/267)) ([913264d](https://github.com/littlebearapps/plainspoken/commit/913264d21236f8c1f21be93034f1941e1e958798))
* **meaning-diff:** list a "so" a fix used to join two sentences as an added reason ([#215](https://github.com/littlebearapps/plainspoken/issues/215)) ([#250](https://github.com/littlebearapps/plainspoken/issues/250)) ([44485e9](https://github.com/littlebearapps/plainspoken/commit/44485e9aeeceff1fc58255cafa35b6db235cef31))
* **profile:** optional [profile] version and updated, and doctor lists the keys a profile doesn't set ([#251](https://github.com/littlebearapps/plainspoken/issues/251)) ([#259](https://github.com/littlebearapps/plainspoken/issues/259)) ([012844a](https://github.com/littlebearapps/plainspoken/commit/012844a48bb08b9e78d03a87d1904b3d70488516))
* **read-only:** let an agent start the checks of five manual-only skills ([#245](https://github.com/littlebearapps/plainspoken/issues/245)) ([#252](https://github.com/littlebearapps/plainspoken/issues/252)) ([3fda9c3](https://github.com/littlebearapps/plainspoken/commit/3fda9c37a7e4b712e76b767d287585115728849b))
* **reader-value:** mark a contract written after publication as a retrofit ([#204](https://github.com/littlebearapps/plainspoken/issues/204)) ([#257](https://github.com/littlebearapps/plainspoken/issues/257)) ([bdfdfc7](https://github.com/littlebearapps/plainspoken/commit/bdfdfc73455cdce849e82b38c28ddfa732c25ed8))
* **status:** say what made a check stale, and show the delivery result ([8866c07](https://github.com/littlebearapps/plainspoken/commit/8866c07e7f442ddf730c56cf836c903e67f2a578))


### Bug Fixes

* **check:** JR's 7d clause agrees with the keep-the-WARN rule ([3844ad4](https://github.com/littlebearapps/plainspoken/commit/3844ad4036f6a48abe3c7f02387252390b40fe6e))
* **check:** leave FAQ sections out of 12d and read a body FAQ's frontmatter copy once ([#208](https://github.com/littlebearapps/plainspoken/issues/208)) ([#265](https://github.com/littlebearapps/plainspoken/issues/265)) ([9f6e4ce](https://github.com/littlebearapps/plainspoken/commit/9f6e4ce671e86bcaccec02804679286bb0fb62b1))
* **engine:** say so when an unexpanded plugin profile means the default ([027f0a9](https://github.com/littlebearapps/plainspoken/commit/027f0a989a2372aae6e342a3b03cbdac1fe4a00a))
* **evals:** a brief date that can't go stale, one small-count rule, traces from trigger runs ([62b490c](https://github.com/littlebearapps/plainspoken/commit/62b490c2fe4b16b41835aa3db460f15e2f71ec63))
* **evals:** the lint grader sees judge-input's stderr and a tail ([#162](https://github.com/littlebearapps/plainspoken/issues/162)) ([cdac5e7](https://github.com/littlebearapps/plainspoken/commit/cdac5e77aec7e563c09276c77f163802c3098867))
* **kaizen:** a kept proposal turns only a setting that clears what it cites ([#212](https://github.com/littlebearapps/plainspoken/issues/212)) ([#266](https://github.com/littlebearapps/plainspoken/issues/266)) ([fbb5e33](https://github.com/littlebearapps/plainspoken/commit/fbb5e33f7fb9539d87edca0f9c76b8eb13c48090))
* **kaizen:** count a shadow rule's INFO fires in the report and the share export ([#240](https://github.com/littlebearapps/plainspoken/issues/240)) ([#258](https://github.com/littlebearapps/plainspoken/issues/258)) ([bdaf363](https://github.com/littlebearapps/plainspoken/commit/bdaf3636a9730beb9881230eb0be6c2a2cf788e7))
* **lint:** r24 says how to straighten quotes in a quoted YAML value ([e21169a](https://github.com/littlebearapps/plainspoken/commit/e21169a6dda48ad119a5150598f7697d2ec704ee))
* **profile:** exempt a name that holds a banned word, once per profile or project ([#243](https://github.com/littlebearapps/plainspoken/issues/243)) ([#264](https://github.com/littlebearapps/plainspoken/issues/264)) ([0142303](https://github.com/littlebearapps/plainspoken/commit/0142303244d584e7f3c2f7f8a3dd6b11b9495b3a))
* **reader-value:** a project can declare its own modules, and jump links can reach HTML ids ([0812645](https://github.com/littlebearapps/plainspoken/commit/0812645bc55d3527d70885162fba882f8ebcea50))
* **register-check:** add an article kind, a sturdier R10 and a check step that records nothing ([becb1ed](https://github.com/littlebearapps/plainspoken/commit/becb1edf64b6cc734839d3035c0c74004ab15c53))
* **skills:** a question about setup's pieces doesn't start setup ([ea01382](https://github.com/littlebearapps/plainspoken/commit/ea0138207f076d7cb5a68c09076f576221e0d145))
* **skills:** a question about setup's pieces doesn't start setup ([0cfb0f6](https://github.com/littlebearapps/plainspoken/commit/0cfb0f6bb9f358ef188d26bc94ea57e93437904a))
* **skills:** Claude can start every skill, and tells you instead of waiting for a yes ([bf69791](https://github.com/littlebearapps/plainspoken/commit/bf69791f7f625bfa60913c2994e1460b645669e4))
* **skills:** Claude can start every skill, and tells you instead of waiting for a yes ([b4eb0ea](https://github.com/littlebearapps/plainspoken/commit/b4eb0ea79ebc9798d73229cbe24f07d561b799cb))
* **skills:** Claude can start every skill, and tells you instead of waiting for a yes ([7858678](https://github.com/littlebearapps/plainspoken/commit/7858678e4f396c8f07390ef22ce78c5568bda5ae))
* **skills:** setup changes nothing unasked, and kaizen apply always waits for a go ([bb1945c](https://github.com/littlebearapps/plainspoken/commit/bb1945c6e89db6a4a3c813987fadeb4fdff8587d))
* **skills:** setup changes nothing unasked, and kaizen apply always waits for a go ([65cfcbd](https://github.com/littlebearapps/plainspoken/commit/65cfcbd44cbc93fa5b862961d313ca099a9d447a))
* **voice:** name the --type route and say what each count counts ([#223](https://github.com/littlebearapps/plainspoken/issues/223)) ([82a5648](https://github.com/littlebearapps/plainspoken/commit/82a564849316ee3416530a33a700e9c71c1ff52f))
* **voice:** redact private anchors and notes from CLI output ([#235](https://github.com/littlebearapps/plainspoken/issues/235)) ([3034d0b](https://github.com/littlebearapps/plainspoken/commit/3034d0b2739c749989c4e325972f80165ef0eb59))
* **write:** the report guard reads more asks and says to start with the block ([#221](https://github.com/littlebearapps/plainspoken/issues/221)) ([d5bedf5](https://github.com/littlebearapps/plainspoken/commit/d5bedf5accd07866cafffc11ded21d7a28624993))
* **write:** the status block sits at the left margin, and open lines aren't played down ([4e6e52f](https://github.com/littlebearapps/plainspoken/commit/4e6e52f61eb7a43ed1488b9da7a01e560bbae69c))


### Ruleset

* block the inflected forms of multi-word bans ([#199](https://github.com/littlebearapps/plainspoken/issues/199)) ([4dc8c20](https://github.com/littlebearapps/plainspoken/commit/4dc8c200c7586d92ad212d0aa338f4fcaace4ce4))
* keep a rule 7d no plain join can clear with no JR reason ([#73](https://github.com/littlebearapps/plainspoken/issues/73)) ([#254](https://github.com/littlebearapps/plainspoken/issues/254)) ([eb77f0c](https://github.com/littlebearapps/plainspoken/commit/eb77f0ceb5b58c4da3a7dd529f2c6817f123352a))
* rule 7 gives a short email the article limit on every route ([#190](https://github.com/littlebearapps/plainspoken/issues/190)) ([24a9f0b](https://github.com/littlebearapps/plainspoken/commit/24a9f0bdb641f8980c43ae229890d700fbf8a595))
* rule 7c asks the judge to quote every failing instance ([#200](https://github.com/littlebearapps/plainspoken/issues/200)) ([#255](https://github.com/littlebearapps/plainspoken/issues/255)) ([f7e5936](https://github.com/littlebearapps/plainspoken/commit/f7e593677862fe7fafd25b2c7620d09a33dac5a2))
* rule 7d's no-long test skips quoted sentences and short lead-ins ([#214](https://github.com/littlebearapps/plainspoken/issues/214), [#201](https://github.com/littlebearapps/plainspoken/issues/201)) ([94e9b01](https://github.com/littlebearapps/plainspoken/commit/94e9b01be06b0fee24fd46ae1f06d58de9c51f11))


### Documentation

* **acceptance:** round 11 results and the 0.13.0 blind reader number ([ca3378c](https://github.com/littlebearapps/plainspoken/commit/ca3378cd5968b53b675250995bc6f82ade7b50c2))
* **contributing:** a ruleset change can also go in by hand, in a pull request the owner merges ([#230](https://github.com/littlebearapps/plainspoken/issues/230)) ([3384af7](https://github.com/littlebearapps/plainspoken/commit/3384af7d985e2e0aadb33a7d4066c9104802ec8d))
* **hermes:** one block to run the four judges and record them with --all ([82b7dcf](https://github.com/littlebearapps/plainspoken/commit/82b7dcfdd7c5c2f59f858c4640b926461c399ebf))
* keep the setup description and two table rows on one line ([a11ae2b](https://github.com/littlebearapps/plainspoken/commit/a11ae2b6d96d36fdd7fe836af2681c0c2738efa6))
* **roadmap:** 0.14.0 lists what's left now the smaller fixes are in ([#234](https://github.com/littlebearapps/plainspoken/issues/234)) ([1fe93e6](https://github.com/littlebearapps/plainspoken/commit/1fe93e609bbd0cff52a1a06b040d6cd42659c2f0))
* **roadmap:** 0.14.0 picks up what 0.13.0 left open ([d3c9eee](https://github.com/littlebearapps/plainspoken/commit/d3c9eee4892d2e4ccaf9522ae8ae799f9fccb686))
* **roadmap:** the reader number is in, and 0.14.0 gains the review fixes ([51a28ba](https://github.com/littlebearapps/plainspoken/commit/51a28ba38ef9086c4cf391e782d31b0544bf0b73))
* **ruleset:** put 4.5.0 at the top of the changelog ([5b429ef](https://github.com/littlebearapps/plainspoken/commit/5b429efe9b505c359d6a894e170b78aa44375992))
* stale sweep against 0.13.0's code ([762afc9](https://github.com/littlebearapps/plainspoken/commit/762afc9e6f41fe2e3dc77edf2a6ba43b77643381))
* update the measured always-on cost ([13999f4](https://github.com/littlebearapps/plainspoken/commit/13999f429b83fba565334baed0b2fdbe6db11569))
* update the measured always-on cost ([c01641f](https://github.com/littlebearapps/plainspoken/commit/c01641fea488e70d38cf9e309601b5d2935408a9))

## [0.13.1](https://github.com/littlebearapps/plainspoken/compare/v0.13.0...v0.13.1) (2026-12-24)

In short: Claude can start any of the thirteen skills. Nine of them used to run only when you typed the command.
They now ask Claude to tell you first and carry on, not wait for a yes. `kaizen calibrate` works the same way, and so does
`setup` once you've asked for it;
`kaizen apply` still needs your approval. The plugin's descriptions now take about 1,000 tokens a session, up from
about 500. To keep a skill for yourself, deny it: see
[the FAQ](guides/faq.md#can-i-stop-the-skills-starting-on-their-own).


### Bug Fixes

* **skills:** Claude can start every skill, and tells you instead of waiting for a yes


## [0.13.0](https://github.com/littlebearapps/plainspoken/compare/v0.12.0...v0.13.0) (2026-11-01)

In short: `meaning-diff` lists the numbers, limits and promises a fix dropped or changed, so the owner can check them.
Rule 7d stops flagging greetings, sign-offs and button lines, and skips its long-sentence test under 150 words.
`judge-input` lints a stale draft itself, and the writing nudge ignores quoted examples.
[#73](https://github.com/littlebearapps/plainspoken/issues/73), [#75](https://github.com/littlebearapps/plainspoken/issues/75)
and [#162](https://github.com/littlebearapps/plainspoken/issues/162) stay open, and the blind readers weren't rerun
([#195](https://github.com/littlebearapps/plainspoken/issues/195)).


### Features

* **engine:** meaning-diff command with a saved baseline and result ([#147](https://github.com/littlebearapps/plainspoken/issues/147)) ([2de3756](https://github.com/littlebearapps/plainspoken/commit/2de37564ecb499acaaecd45c384644992a246a92))
* **engine:** meaning-diff lists dropped limits and flipped promises ([#147](https://github.com/littlebearapps/plainspoken/issues/147)) ([cb94930](https://github.com/littlebearapps/plainspoken/commit/cb949302f272b9c47af378e4ccb58f218f6e44c8))
* **engine:** meaning-diff word lists and marker counting ([#147](https://github.com/littlebearapps/plainspoken/issues/147)) ([141138c](https://github.com/littlebearapps/plainspoken/commit/141138ca3941fc425eab876be817a0cf938b62fa))
* **engine:** status lists meaning changes for the owner ([#147](https://github.com/littlebearapps/plainspoken/issues/147)) ([2eea947](https://github.com/littlebearapps/plainspoken/commit/2eea94739d98d01766d25cef49b5ee6497dcfa23))
* **evals:** eval rewrite and rewrite-delta list meaning changes ([#147](https://github.com/littlebearapps/plainspoken/issues/147)) ([f68f464](https://github.com/littlebearapps/plainspoken/commit/f68f464731b68809bccf892e77ceecdf498f8d05))
* **skills:** check and humanize list meaning changes for the owner ([#147](https://github.com/littlebearapps/plainspoken/issues/147)) ([c8720a0](https://github.com/littlebearapps/plainspoken/commit/c8720a0f4b32e599ad6b1f246cebe6b6b83d94e5))


### Bug Fixes

* **check:** judge-input lints a stale draft itself and prints the lint on stderr ([#162](https://github.com/littlebearapps/plainspoken/issues/162)) ([69185fe](https://github.com/littlebearapps/plainspoken/commit/69185fe1352d51799434a32e03a0ce0aa882204a))
* **check:** one call lints and prints the judge input, so the lint is never thrown away ([#162](https://github.com/littlebearapps/plainspoken/issues/162)) ([76ae278](https://github.com/littlebearapps/plainspoken/commit/76ae2781519e3cd5522d41e9ba8c1b2069edcca7))
* **check:** rule 7d doesn't count a greeting or sign-off as a sentence ([#148](https://github.com/littlebearapps/plainspoken/issues/148)) ([97e0267](https://github.com/littlebearapps/plainspoken/commit/97e026767252b49e41a12305c8d122df38db719f))
* **check:** rule 7d doesn't count a link or button line as a sentence ([#186](https://github.com/littlebearapps/plainspoken/issues/186)) ([1754cb2](https://github.com/littlebearapps/plainspoken/commit/1754cb25cac2dba411053d1f4e51a7d34f5307f8))
* **check:** short pieces get only 7d's short-run test ([#148](https://github.com/littlebearapps/plainspoken/issues/148)) ([8dedcb9](https://github.com/littlebearapps/plainspoken/commit/8dedcb96acad4946094731bfe747ff8e6f5f8fb4))
* **hooks:** ignore quoted example writing requests ([5c787f3](https://github.com/littlebearapps/plainspoken/commit/5c787f32c45af2b10bb67e6767b9c8ec0ebbded5))
* **meaning:** cap status's M lines, read a damaged result as stale, scope the skill calls ([#147](https://github.com/littlebearapps/plainspoken/issues/147)) ([75a73a8](https://github.com/littlebearapps/plainspoken/commit/75a73a8c479bf575bdd6741ec9d648409525d44c))
* **meaning:** compare a write run's edits against its first draft ([#189](https://github.com/littlebearapps/plainspoken/issues/189)) ([5bdfcbc](https://github.com/littlebearapps/plainspoken/commit/5bdfcbc00c3d52cf0d8ae6857a801dae1e8c4d23))
* **write:** save the first draft, and compare last in write and humanize ([#189](https://github.com/littlebearapps/plainspoken/issues/189)) ([5573027](https://github.com/littlebearapps/plainspoken/commit/557302789f4f165145bb1df6265b0de7f4072bd7))


### Ruleset

* record that rule 7d skips link and button lines ([#186](https://github.com/littlebearapps/plainspoken/issues/186)) ([1f17e8a](https://github.com/littlebearapps/plainspoken/commit/1f17e8a2955308a092f035f88966d1195a7c5224))
* skip rule 7d's no-long-sentence test under 150 words ([#148](https://github.com/littlebearapps/plainspoken/issues/148)) ([8a09286](https://github.com/littlebearapps/plainspoken/commit/8a09286d038d12288bd56bed2929779091d1da5d))


### Documentation

* a plain summary and corrected issue links for 0.12.0, and a roadmap for 0.13.0 ([753ade7](https://github.com/littlebearapps/plainspoken/commit/753ade7a3f1d3d53ac4b0d97da09ab7286b9b4e4))
* **acceptance:** round 9 and round 10 results ([b373f5a](https://github.com/littlebearapps/plainspoken/commit/b373f5a253b7559238b05acf3b92883e2d2bc7e6))
* **facts:** record the locale option probe and the Codex live checks ([5107b14](https://github.com/littlebearapps/plainspoken/commit/5107b149713d3313bf2cd455a4c713918f2a0866))
* **hosts:** judge-input prints the lint on stderr; eval: no lint to /dev/null ([#162](https://github.com/littlebearapps/plainspoken/issues/162)) ([69e31ac](https://github.com/littlebearapps/plainspoken/commit/69e31ac55f075d73679f7cc7ee71051b022ad348))
* **roadmap:** [#147](https://github.com/littlebearapps/plainspoken/issues/147), [#148](https://github.com/littlebearapps/plainspoken/issues/148) and [#162](https://github.com/littlebearapps/plainspoken/issues/162) are built for 0.13.0 ([02311d6](https://github.com/littlebearapps/plainspoken/commit/02311d6492579f299a73d1c36d58a5b7ac0b60bc))
* say 7d skips link and button lines ([#186](https://github.com/littlebearapps/plainspoken/issues/186)) ([4be2515](https://github.com/littlebearapps/plainspoken/commit/4be2515cbde61b72c05d20ddd0db056de1911b52))
* say 7d skips the long-sentence test in short pieces ([#148](https://github.com/littlebearapps/plainspoken/issues/148)) ([9dd7d4c](https://github.com/littlebearapps/plainspoken/commit/9dd7d4c679c643e437a87cd4ab158ef692c8007b))

## [0.12.0](https://github.com/littlebearapps/plainspoken/compare/v0.11.0...v0.12.0) (2026-10-30)

In short: the publish gate, write guard and kaizen nudge now run in Codex and Hermes Agent, `doctor` checks an
install, optional checks read the writing in tool calls and chat replies, and the judges wait for a read lint and a
current claims status. Write reports copy their figures from the engine and are sent back when they ask the owner about
lines the engine doesn't list. [#75](https://github.com/littlebearapps/plainspoken/issues/75) and
[#162](https://github.com/littlebearapps/plainspoken/issues/162) stay open: their fixes shipped, but round 8 showed
they don't fully hold yet.


### Features

* **adapt:** intake forms offer the common situations in the reader's words, plus a "not sure where to start" option ([38bbd18](https://github.com/littlebearapps/plainspoken/commit/38bbd18acd7560c4532ac1cb97563ab452b43e36))
* **ci:** lint verdict diff on a public corpus, base against head ([fe6f66d](https://github.com/littlebearapps/plainspoken/commit/fe6f66de517744be8b6e9129b4e9b7e039e81e3e)), closes [#100](https://github.com/littlebearapps/plainspoken/issues/100)
* **codex:** publish gate, write guard and kaizen nudge hooks ([5d83728](https://github.com/littlebearapps/plainspoken/commit/5d8372892171bae962c1b3a69bdba62ca40688eb)), closes [#88](https://github.com/littlebearapps/plainspoken/issues/88)
* **copy-audit:** a decision page runs in the order of the reader's questions, with the action once they can decide, and a site keeps one name per thing ([4a715c2](https://github.com/littlebearapps/plainspoken/commit/4a715c2f87ebaf02faf7f342a24605dc64be65e7))
* **eval:** drift check for judge runs and trigger evals ([fbadefd](https://github.com/littlebearapps/plainspoken/commit/fbadefd57f81796ef136d8b3fb7c879f3b64d652)), closes [#102](https://github.com/littlebearapps/plainspoken/issues/102)
* **hermes:** publish gate, write guard and kaizen nudge hooks ([6ae264b](https://github.com/littlebearapps/plainspoken/commit/6ae264b10c1c9bf7cc5c3b7e319c0216a1ce2ebd)), closes [#90](https://github.com/littlebearapps/plainspoken/issues/90)
* **hooks:** check the writing in a tool call (an email, a post, a message) before it goes out ([ba3eeb5](https://github.com/littlebearapps/plainspoken/commit/ba3eeb589e0b2b80c5cac49c32ccef514848a960)), closes [#124](https://github.com/littlebearapps/plainspoken/issues/124)
* **hooks:** tell you what the lint found in a draft written into the chat reply, never the model ([e2b240b](https://github.com/littlebearapps/plainspoken/commit/e2b240b23e1efa967c1e33e80b32dca5673ce1aa)), closes [#125](https://github.com/littlebearapps/plainspoken/issues/125)
* **kaizen:** add a neutral mining-drafter agent for kaizen mine ([b2b3002](https://github.com/littlebearapps/plainspoken/commit/b2b30020daf01257ac1cd5cf7c779f66393ecb0b))
* **kaizen:** apply every approved proposal with `kaizen apply --all-approved` ([817573c](https://github.com/littlebearapps/plainspoken/commit/817573cce01737c32cb73eabe5e4563ca5b63aa5))
* **kaizen:** share one monthly proposal cap between calibrate and mine ([c4fceeb](https://github.com/littlebearapps/plainspoken/commit/c4fceebb83948ff017231c1e1ba62ff929d15833))
* **kaizen:** show an apply to a checkout as awaiting release until it ships ([8a45ba8](https://github.com/littlebearapps/plainspoken/commit/8a45ba8d22df5a627855254d0a1147bdedfd8a24))
* **locale:** the locale option now sets which English the skills write in, overridable by [locale] variant ([122df3c](https://github.com/littlebearapps/plainspoken/commit/122df3c4f2fddc4396639c37e065426eb3217d86)), closes [#121](https://github.com/littlebearapps/plainspoken/issues/121)
* **plain-language:** a reader who uses a term may not know it; the persona describes exposure, not ability ([f0870a7](https://github.com/littlebearapps/plainspoken/commit/f0870a7b4c99a1cd7b0002254de35b1ce939271e))
* **plain-language:** flag words that hide scope, goals the source never gave, and parts named before their job ([904e304](https://github.com/littlebearapps/plainspoken/commit/904e304ebdf9e6c11fd28735bf4e76cb84be848c))
* **register-check:** first contact judges the easy no by the message's shape and flags sales scaffolding ([8c43b14](https://github.com/littlebearapps/plainspoken/commit/8c43b1426710fa8564c1f3406c992135740bea5c))
* **register-check:** flag a limit worded as if more evidence would make the outcome promisable ([ba548e7](https://github.com/littlebearapps/plainspoken/commit/ba548e71fed7cb9d762cecc646fcf8485075606e))
* **setup:** warn-only host checks in setup, and a doctor command ([#119](https://github.com/littlebearapps/plainspoken/issues/119)) ([86b262b](https://github.com/littlebearapps/plainspoken/commit/86b262b44ef8e2e9aa6252b9bc61cc8c104a3f2b))
* **write:** a multi-section page reads section design before its headings are written ([bd8db11](https://github.com/littlebearapps/plainspoken/commit/bd8db11a9d16a639b59ec133ac0a4b9b23bc3fbe))
* **write:** a recommendation someone else carries out names the item, the change, the role and the confirmation ([556e05f](https://github.com/littlebearapps/plainspoken/commit/556e05f5fe884b583b489a9312e40204cf424b87))
* **write:** check the premise of a message about the reader's own material before drafting it ([8344f07](https://github.com/littlebearapps/plainspoken/commit/8344f07daf0b9978e4b4b7e529f9084390db634b))
* **write:** replies answer each question asked, acknowledge a raised worry first, and ask what settles a missing fact ([270491c](https://github.com/littlebearapps/plainspoken/commit/270491c4d9ccf591fe0bd803bfd5181d0a764e67))


### Bug Fixes

* **check:** a 7d fix joins neighbours in their own words or keeps the WARN, never pads ([#165](https://github.com/littlebearapps/plainspoken/issues/165)) ([6042ad3](https://github.com/littlebearapps/plainspoken/commit/6042ad32da431d294d600c98230ded0dfd029493))
* **check:** a profile's stricter dash cap now holds in social posts, and en dashes can be capped ([a23a907](https://github.com/littlebearapps/plainspoken/commit/a23a9072043230f78e0a96028b1938ac04b59d47)), closes [#104](https://github.com/littlebearapps/plainspoken/issues/104)
* **claims:** a brief's call to action is a source, and a pinned claim is judged on its passage ([#167](https://github.com/littlebearapps/plainspoken/issues/167)) ([095ed4e](https://github.com/littlebearapps/plainspoken/commit/095ed4ebf61f04e9f5e8a4ba8385d9978845e138))
* **claims:** any result for a client is sensitive, named or not ([c080629](https://github.com/littlebearapps/plainspoken/commit/c080629c180dd79d5faef2ad2cc6e48d77289909)), closes [#76](https://github.com/littlebearapps/plainspoken/issues/76)
* **claims:** chain one step's CLI calls with && instead of one Bash call each ([e17bd14](https://github.com/littlebearapps/plainspoken/commit/e17bd1448991febbd22b1179f62fab3df16a543b)), closes [#78](https://github.com/littlebearapps/plainspoken/issues/78)
* **copy-audit:** a review the reader asked for states the problem plainly ([6c293a6](https://github.com/littlebearapps/plainspoken/commit/6c293a6160ae4e9d89b6fb73aa4ea9181b7bc839))
* **copy-audit:** call a pattern seen once a single example, as the evidence guide does ([37007dc](https://github.com/littlebearapps/plainspoken/commit/37007dc1fa61c30c992e49649f1f25addbd4a780))
* **evals:** a spelled count of names the source lists is derived, not new ([#169](https://github.com/littlebearapps/plainspoken/issues/169)) ([7581f00](https://github.com/littlebearapps/plainspoken/commit/7581f000452fb93ac99f2440e8fadb92403468ff)), closes [#158](https://github.com/littlebearapps/plainspoken/issues/158)
* **gate:** say nothing is gated when warn or block has no [gate] paths ([db79fe3](https://github.com/littlebearapps/plainspoken/commit/db79fe30f72f16eebd2912bc7609088f05af23a3)), closes [#94](https://github.com/littlebearapps/plainspoken/issues/94)
* **hermes:** pass block-mode integrity findings through and say when a hook couldn't run ([#112](https://github.com/littlebearapps/plainspoken/issues/112)) ([2ffd00a](https://github.com/littlebearapps/plainspoken/commit/2ffd00a26241c2a483b589a10b4e7f42d2d3703a))
* **hooks:** catch owner decisions and asks beside listed claims in the report guard ([#170](https://github.com/littlebearapps/plainspoken/issues/170)) ([a649081](https://github.com/littlebearapps/plainspoken/commit/a6490811785fb6b78b7ae5b1f0e79d65b7e78255)), refs [#75](https://github.com/littlebearapps/plainspoken/issues/75)
* **hooks:** expand literal assignments made earlier in the command in the write guard ([#164](https://github.com/littlebearapps/plainspoken/issues/164)) ([b638992](https://github.com/littlebearapps/plainspoken/commit/b6389924ca9053437b73c8a694b38351fd273bfe)), closes [#161](https://github.com/littlebearapps/plainspoken/issues/161)
* **hooks:** send back a write report that leaves out the status block ([#172](https://github.com/littlebearapps/plainspoken/issues/172)) ([885cf91](https://github.com/littlebearapps/plainspoken/commit/885cf91600304cc704c11af4360bda7080fd28af)), closes [#171](https://github.com/littlebearapps/plainspoken/issues/171)
* **hooks:** show the flagged lines in the tool-call check's ask prompt ([#153](https://github.com/littlebearapps/plainspoken/issues/153)) ([2552c1f](https://github.com/littlebearapps/plainspoken/commit/2552c1f589f51a325932c6f302e174fac5df88df)), closes [#152](https://github.com/littlebearapps/plainspoken/issues/152)
* **hooks:** the writing nudge no longer fires on questions about hooks or on tech tasks that mention emails ([f03492e](https://github.com/littlebearapps/plainspoken/commit/f03492ef0c2349d524e006aa654edda7e2a9f29e)), refs [#125](https://github.com/littlebearapps/plainspoken/issues/125)
* **humanize:** a request for the text only gets the text only ([#159](https://github.com/littlebearapps/plainspoken/issues/159)) ([faaa186](https://github.com/littlebearapps/plainspoken/commit/faaa186348326efcc1821da1a198006b0d7071b5)), closes [#157](https://github.com/littlebearapps/plainspoken/issues/157)
* **humanize:** read the voice profile when used on its own ([a6ec638](https://github.com/littlebearapps/plainspoken/commit/a6ec6385e7cbe3c26b5e29b6a4daf2fe3ce3b592)), closes [#98](https://github.com/littlebearapps/plainspoken/issues/98)
* **lint:** report which fields were read, and document checking a post's other fields ([#115](https://github.com/littlebearapps/plainspoken/issues/115)) ([0940cee](https://github.com/littlebearapps/plainspoken/commit/0940cee6baa93ae151491435c25ac443e613159a))
* **lint:** say lint only and give BLOCK/WARN counts in the heading, never CLEAN above WARNs ([#114](https://github.com/littlebearapps/plainspoken/issues/114)) ([3b3a842](https://github.com/littlebearapps/plainspoken/commit/3b3a8428aedd5f2c7acdfe59fdc19de41b7e0d33))
* **plain-language:** a rewrite changes only the lines it flagged ([32507d6](https://github.com/littlebearapps/plainspoken/commit/32507d6dfe764e8fbc6a0356364263953e73f58b))
* **profile:** the default profile no longer sets a locale, so default-profile reports need one re-check ([791e0bc](https://github.com/littlebearapps/plainspoken/commit/791e0bc2728292bad2926c964f953d019e48b684)), closes [#121](https://github.com/littlebearapps/plainspoken/issues/121)
* **reader-value:** chain one step's CLI calls with && instead of one Bash call each ([cfc1725](https://github.com/littlebearapps/plainspoken/commit/cfc172590342dd936bfb5da3c3c5c46889720ab8)), closes [#92](https://github.com/littlebearapps/plainspoken/issues/92)
* **write:** a limit that would change the reader's decision sits beside its claim, not at the close ([641fe6f](https://github.com/littlebearapps/plainspoken/commit/641fe6f38b8f447ae165f3da5a02a195312ddc77))
* **write:** a report that asks the owner to check a line the engine doesn't list is sent back to cut or hold it ([99799b6](https://github.com/littlebearapps/plainspoken/commit/99799b6230183189b09089b52000b20cb5875637)), refs [#75](https://github.com/littlebearapps/plainspoken/issues/75)
* **write:** copy the report's figures and statuses from the engine lines ([#168](https://github.com/littlebearapps/plainspoken/issues/168)) ([1355edb](https://github.com/littlebearapps/plainspoken/commit/1355edbb3a72c3eba313ec47cf4589347ea35c4f)), closes [#163](https://github.com/littlebearapps/plainspoken/issues/163)
* **write:** judges wait for a current claims status and a read lint ([#166](https://github.com/littlebearapps/plainspoken/issues/166)) ([ef53ee4](https://github.com/littlebearapps/plainspoken/commit/ef53ee49ec7907a5ec621eb6d20fe6ac6664f2f1)), closes [#160](https://github.com/littlebearapps/plainspoken/issues/160), refs [#162](https://github.com/littlebearapps/plainspoken/issues/162)
* **write:** label the report's Reader value line as outline-only ([#116](https://github.com/littlebearapps/plainspoken/issues/116)) ([c50208c](https://github.com/littlebearapps/plainspoken/commit/c50208cf653afced3cbd4648252620ab5f1c8c7b))


### Documentation

* a short README hub, with install, configuration, checking, claims, FAQ and troubleshooting guides ([9856d57](https://github.com/littlebearapps/plainspoken/commit/9856d57f39f63b5197a837a5104333798992898d))
* **acceptance:** round 7 (paused) and round 8 results ([#173](https://github.com/littlebearapps/plainspoken/issues/173)) ([c533408](https://github.com/littlebearapps/plainspoken/commit/c5334089019d8e54613a190fc5b3ac4d0d6f1918))
* **changelog:** plain summaries per release, the releases before 0.5.0, and corrected 0.5.0 and 0.6.0 entries ([1ab3ea2](https://github.com/littlebearapps/plainspoken/commit/1ab3ea2c34d45192ffdaf43745c849eaaec0326e))
* **check:** a report-only route that never edits the file ([#117](https://github.com/littlebearapps/plainspoken/issues/117)) ([0f0f29a](https://github.com/littlebearapps/plainspoken/commit/0f0f29a5fb851873f0a75b6c2df69d844af5f0dd))
* contributing, code of conduct, security, support, roadmap, and issue and PR templates ([b3a3cfb](https://github.com/littlebearapps/plainspoken/commit/b3a3cfb4905ec08cb3aa1c48d21a3353dbf15c7b))
* **evidence-method:** studying other organisations' pages starts from one question, tests fit against the profile, and says what was and wasn't taken ([93cdff4](https://github.com/littlebearapps/plainspoken/commit/93cdff43dc0ff148b734c1985ac529d64b301eb1))
* explain the tool-call check, its modes per host and what it can't see ([0ef7af4](https://github.com/littlebearapps/plainspoken/commit/0ef7af4b264855570c5bdd9d5a5a756f97f5626b)), closes [#124](https://github.com/littlebearapps/plainspoken/issues/124)
* **facts:** record the round-8 live probes of the tool-call and chat-reply checks ([#155](https://github.com/littlebearapps/plainspoken/issues/155)) ([c283622](https://github.com/littlebearapps/plainspoken/commit/c283622b248f0d5b9a02a28b30adb91e2261bdd8))
* **facts:** sandbox writes to .plainspoken, and omitClaudeMd on 2.1.308 ([166b14f](https://github.com/littlebearapps/plainspoken/commit/166b14f1c379f01a0974775a8c9450c2688e9ea9))
* Hermes launch flags, README versions, what a judge record proves, what stays on disk ([#118](https://github.com/littlebearapps/plainspoken/issues/118)) ([ccdbed6](https://github.com/littlebearapps/plainspoken/commit/ccdbed62a570a170f25949cde33cbb32218cb604))
* **kaizen:** K1–K6 evidence as of 2026-10-23 ([45e9f64](https://github.com/littlebearapps/plainspoken/commit/45e9f64c5d9e7b0ace2eb5cd51124d30e2686fd0))
* **locale:** say what the locale setting does, who wins, and how to set it on each host ([1b888c2](https://github.com/littlebearapps/plainspoken/commit/1b888c23c9f5d1cf1267797b97856ba336e66ec3)), closes [#121](https://github.com/littlebearapps/plainspoken/issues/121)
* point questions and ideas to GitHub Discussions ([befba93](https://github.com/littlebearapps/plainspoken/commit/befba93d6feeec77b8ab0d22092fb72abe37dc8d)), closes [#122](https://github.com/littlebearapps/plainspoken/issues/122)
* say Codex asks you to trust plainspoken's hooks again after every update ([19c1353](https://github.com/littlebearapps/plainspoken/commit/19c13533d812ce472747b7ef029e7d8352767c09))
* **voice:** one profile for every kind of writing ([#105](https://github.com/littlebearapps/plainspoken/issues/105)) ([9ed4c67](https://github.com/littlebearapps/plainspoken/commit/9ed4c67c35aca239550f3d9b2d4855361f580877))

## [0.11.0](https://github.com/littlebearapps/plainspoken/compare/v0.10.1...v0.11.0) (2026-10-22)

In short: the claims checker gets its own golden set to be measured against, the judges wait until open lint findings
are dealt with, and the writing nudge and write guard misfire less.


### Features

* **evals:** claims-checker golden set and an eval claims runner ([8d4c484](https://github.com/littlebearapps/plainspoken/commit/8d4c484434efc028223b3ebf78947d2a65bcb73c)), closes [#59](https://github.com/littlebearapps/plainspoken/issues/59)


### Bug Fixes

* **check:** a 7d join links with "and" or "but" and adds nothing ([9f0f875](https://github.com/littlebearapps/plainspoken/commit/9f0f8750f4b280aaa9ca8d0a85b8a35fb9bdb138)), closes [#73](https://github.com/littlebearapps/plainspoken/issues/73)
* **check:** judge-input holds back an open lint BLOCK or WARN ([d7cac24](https://github.com/littlebearapps/plainspoken/commit/d7cac24818579c9a51233102ab739567eb6e8bbb)), closes [#74](https://github.com/littlebearapps/plainspoken/issues/74)
* **hooks:** write guard lets reads through and reads a script run by name ([52195c6](https://github.com/littlebearapps/plainspoken/commit/52195c6a499a61a94bf486dd2898a589f1d96b7a)), closes [#57](https://github.com/littlebearapps/plainspoken/issues/57)
* **judges:** input_digest hashes the whole judge-input line ([e8d1463](https://github.com/littlebearapps/plainspoken/commit/e8d1463333859fbec6a71089b11c5eec0bd397ab)), closes [#61](https://github.com/littlebearapps/plainspoken/issues/61)
* **nudge:** ignore host wrapper blocks before reading the ask ([36bc1d5](https://github.com/littlebearapps/plainspoken/commit/36bc1d532651ae33a0a9b1b15dfab14c3e122a1e)), closes [#55](https://github.com/littlebearapps/plainspoken/issues/55)
* **status:** the words line says what it counts ([281e2bc](https://github.com/littlebearapps/plainspoken/commit/281e2bc4e90ff6056c1c85dea3bdce37a4223532)), closes [#63](https://github.com/littlebearapps/plainspoken/issues/63)

## [0.10.1](https://github.com/littlebearapps/plainspoken/compare/v0.10.0...v0.10.1) (2026-10-22)

In short: drafting is routed by the size of the piece, not its name, lint findings are fixed before the judges run,
and judge-record and claims refuse replies built by hand or written by a shell command.


### Bug Fixes

* **check:** fix lint findings before the judges; write does it before claims ([eeed1b7](https://github.com/littlebearapps/plainspoken/commit/eeed1b7b8d977e8522b07ca7cde483968c514083)), closes [#42](https://github.com/littlebearapps/plainspoken/issues/42)
* **claims:** refuse shell writes to reply files and the ledger; judge each claim's binding ([d835da7](https://github.com/littlebearapps/plainspoken/commit/d835da790074a952e77063fade80609ad8a8b033)), closes [#44](https://github.com/littlebearapps/plainspoken/issues/44)
* **evals:** fact graders take numbers in words, and the bin thread needn't name its own council ([c9862de](https://github.com/littlebearapps/plainspoken/commit/c9862deb92ba71d0d5c9e02a2e4699452a56248c)), closes [#47](https://github.com/littlebearapps/plainspoken/issues/47)
* judge-record refuses a reply to a hand-built judge input ([5670d36](https://github.com/littlebearapps/plainspoken/commit/5670d36f07b502ccac619e0e60cab5fa978dd53b)), closes [#43](https://github.com/littlebearapps/plainspoken/issues/43)
* route drafting by the piece's size, not its type name ([48c9580](https://github.com/littlebearapps/plainspoken/commit/48c95808ce9d86cab48f2310f779768e874339de)), closes [#37](https://github.com/littlebearapps/plainspoken/issues/37)
* **write:** needs the owner comes from the ledger; a fact labelled opinion fails claims ([396ed13](https://github.com/littlebearapps/plainspoken/commit/396ed13e9db5ccf09dc86ca0509390e948a5c42e)), closes [#45](https://github.com/littlebearapps/plainspoken/issues/45)
* **write:** start the report with the status block, shortfall after it ([3bb5a30](https://github.com/littlebearapps/plainspoken/commit/3bb5a30cb4c67adf8616b144dd0f4ffd5a55f07f)), closes [#41](https://github.com/littlebearapps/plainspoken/issues/41)

## [0.10.0](https://github.com/littlebearapps/plainspoken/compare/v0.9.0...v0.10.0) (2026-10-22)

In short: `check --no-record` for a look that records nothing, `judge-record --all`, briefs as saved claims sources
with `claims stamp`, many check and write fixes, and Hermes Agent's install scan now rates the plugin safe.


### Features

* **check:** add --no-record, a read-only lint that records no kaizen events ([a64ebc8](https://github.com/littlebearapps/plainspoken/commit/a64ebc8e81fd9e13958391a0dd181c2f7e5c74a9)), closes [#1](https://github.com/littlebearapps/plainspoken/issues/1)
* **check:** record all four judge replies in one call with `judge-record --all` ([d30fb14](https://github.com/littlebearapps/plainspoken/commit/d30fb144a662896f8557c85914868e1e8910f292)), closes [#28](https://github.com/littlebearapps/plainspoken/issues/28)
* **claims:** brief as a saved source, `claims stamp`, and a plain edit/record order ([9c02702](https://github.com/littlebearapps/plainspoken/commit/9c02702efed7a623a44db18f144379eb0146a6e6)), closes [#31](https://github.com/littlebearapps/plainspoken/issues/31)


### Bug Fixes

* **check:** name only the tripped 12f slop metrics, with values and limits ([1ae3365](https://github.com/littlebearapps/plainspoken/commit/1ae3365d844a2b3422291debec5301b6cebde225)), closes [#26](https://github.com/littlebearapps/plainspoken/issues/26)
* **check:** one fix rule (cut, join, split or restate) that the 7d and 12f remedies fit ([36ecffd](https://github.com/littlebearapps/plainspoken/commit/36ecffdaa71fa61d917344024facab04e74eb3cd)), closes [#30](https://github.com/littlebearapps/plainspoken/issues/30)
* **check:** say which edits are fix passes and report from run.py status ([ed25d24](https://github.com/littlebearapps/plainspoken/commit/ed25d2438dafd7193b3b45bc703dbe4f6005b73c)), closes [#29](https://github.com/littlebearapps/plainspoken/issues/29)
* **check:** scale the 12f opening-repetition limit with length ([ba8bcbb](https://github.com/littlebearapps/plainspoken/commit/ba8bcbb7f7acaac8d7f32684a281e121701565f3)), closes [#25](https://github.com/littlebearapps/plainspoken/issues/25)
* **eval:** count numbers in words, and list derived numbers apart from new ones ([14996f1](https://github.com/littlebearapps/plainspoken/commit/14996f13b8f99a43fb1abbb4e3acd0d3aecbe9ae)), closes [#33](https://github.com/littlebearapps/plainspoken/issues/33)
* **evals:** grade only the piece between the markers, and drop the club name from the netball facts ([a003eea](https://github.com/littlebearapps/plainspoken/commit/a003eea9d48b2853f08bcf23ac18e5bbd23c360d)), closes [#34](https://github.com/littlebearapps/plainspoken/issues/34)
* **kaizen:** apply --target profile edits the proposal's own profile ([e99a2a1](https://github.com/littlebearapps/plainspoken/commit/e99a2a1df6ab7cf8c033582b87f00e8f0b882ca2)), closes [#2](https://github.com/littlebearapps/plainspoken/issues/2)
* **skills:** run the profile call as an explicit first step, not a load-time command ([d668820](https://github.com/littlebearapps/plainspoken/commit/d6688202f2acacb696ec5bb089dc8126b0659e5f)), closes [#12](https://github.com/littlebearapps/plainspoken/issues/12)
* **write:** raise a length the sources can't carry before drafting, and report the real word count ([f405242](https://github.com/littlebearapps/plainspoken/commit/f405242070c7a24a11034b4e30c265405f4a02da)), closes [#32](https://github.com/littlebearapps/plainspoken/issues/32)
* **write:** report the check and claims results from the engine, never from memory ([0e08d3f](https://github.com/littlebearapps/plainspoken/commit/0e08d3f7c0d47b40cb386a1eedcfca13525fea16)), closes [#24](https://github.com/littlebearapps/plainspoken/issues/24)
* **write:** run claims before the check, so claims edits don't force a second round of judges ([36c9e4a](https://github.com/littlebearapps/plainspoken/commit/36c9e4a4258d7f1ce28eab88e26653ccb32821f8)), closes [#27](https://github.com/littlebearapps/plainspoken/issues/27)
* **write:** the short-piece lint never stands in for write's check and claims steps ([d2c215b](https://github.com/littlebearapps/plainspoken/commit/d2c215b32bbf290540eef555168c7a133e5f3e81)), closes [#23](https://github.com/littlebearapps/plainspoken/issues/23)

## [0.9.0](https://github.com/littlebearapps/plainspoken/compare/v0.8.0...v0.9.0) (2026-10-21)

In short: asks for a long piece now go to write, and write always runs its check and claims steps instead of skipping
them.


### Features

* long-form asks go to write with the full check; write never skips its check and claims steps ([#20](https://github.com/littlebearapps/plainspoken/issues/20)) ([cf1a1a7](https://github.com/littlebearapps/plainspoken/commit/cf1a1a7b9a4d04de4d68d5f8869a33fbb432bc6f))

## [0.8.0](https://github.com/littlebearapps/plainspoken/compare/v0.7.0...v0.8.0) (2026-10-21)

In short: humanize cuts empty claims instead of restating them and writes as the sender would, and write and check
start on more kinds of request, such as text messages, scripts and a single line.


### Features

* tuned humanize, write and check from the pre-v1.0 eval campaign; drafting, long-form and fix eval suites ([#17](https://github.com/littlebearapps/plainspoken/issues/17)) ([5717832](https://github.com/littlebearapps/plainspoken/commit/57178320ca211540c3360041ba28c0cc45786af4))

## [0.7.0](https://github.com/littlebearapps/plainspoken/compare/v0.6.1...v0.7.0) (2026-10-21)

In short: an optional writing nudge and drafting rule, lint after edits in Codex and Hermes Agent, `check -` for text
on stdin, `/plainspoken:setup` to switch the pieces on or off, and a user-wide config file.


### Features

* writing nudge, drafting rule, setup, hooks in Codex and Hermes, humanize trigger fix ([#14](https://github.com/littlebearapps/plainspoken/issues/14)) ([b7e883f](https://github.com/littlebearapps/plainspoken/commit/b7e883f9885d13adb993a6d3e22547e99ac75330))

## [0.6.1](https://github.com/littlebearapps/plainspoken/compare/v0.6.0...v0.6.1) (2026-10-21)

In short: a test-only fix that keeps Trello credentials in your shell out of the tests, plus the `stable` branch,
which holds the latest release and is what Hermes Agent installs follow.


### Bug Fixes

* **tests:** keep shell Trello credentials out of the CLI tests ([ac48aec](https://github.com/littlebearapps/plainspoken/commit/ac48aecf22f8a971fc4150b10cea498055f5e0ff))

## [0.6.0](https://github.com/littlebearapps/plainspoken/compare/v0.5.0...v0.6.0) (2026-10-21)

In short: plainspoken installs in Codex and Hermes Agent as well as Claude Code, with the same skills, agents and
engine. The hooks still ran in Claude Code only.

### Highlights

plainspoken now installs in Codex and Hermes Agent as well as Claude Code. The same skills, agents and engine run in
all three; each new host gets a short note on how to run the skills there (`hosts/codex.md`, `hosts/hermes.md`), and
the judges and checkers run as separate one-shot processes with a fresh context, built by `run.py agent-prompt`.

- **Codex:** `codex plugin marketplace add littlebearapps/lba-plugins`, then `codex plugin add plainspoken@lba-plugins`.
- **Hermes Agent:** `hermes plugins install littlebearapps/plainspoken --enable`. Hermes rates the plugin "caution"
  and asks you to confirm; over SSH or in a script, review the findings and add `--force`.
- Not yet outside Claude Code: the hooks (lint after each edit, publish gate, kaizen nudges) and the install-time
  settings. Run the check yourself before anything goes out. (Lint and the integrity check came to Codex and
  Hermes in 0.7.0)

### Features

* install in Codex and Hermes Agent ([875c23e](https://github.com/littlebearapps/plainspoken/commit/875c23ed872fa74cc1b4662ce0df17dad75138c1))


### Bug Fixes

* clear the Hermes install scan's avoidable HIGH findings ([987afd5](https://github.com/littlebearapps/plainspoken/commit/987afd567b94d623679b78fd11157bd6fea0d444))

## 0.5.0 — first public release (2026-10-20)

In short: the first public release, under the MIT licence, with 11 skills, 4 agents and ruleset 4.3.0.

plainspoken is a Claude Code plugin that helps Claude write like a person: specific, honest and plain, in a stated
voice, with every claim traceable to a saved source. It checks drafts for the patterns that make text read as
machine-written, explains each finding, and only ever fixes by removing the pattern. It runs on Python 3.11+ with the
standard library only. This is the first public release, under the MIT licence.

### Skills

- **check:** lints a draft, sends it to four isolated judges, merges their verdicts and runs up to two removal-only
  fix passes. It ends on PASS, FAIL, UNRESOLVED or INCOMPLETE. A WARN is fixed or kept with a one-line reason that an
  isolated reviewer (JR) accepts or rejects.
- **humanize:** rewrites a draft without a full check, from a pattern catalogue adapted from blader/humanizer (MIT).
- **write, plain-language, voice, copy-audit, register-check, adapt:** draft from notes, make writing plainer (with
  the `cold-reader` agent for long texts), build a voice profile from your own samples, audit buyer-facing copy
  against its evidence, flag a message that reads wrong for its kind, and draft platform versions of a post. Nothing
  is ever posted or sent.
- **claims:** a claim ledger per article. Every number, quote, name and date is pinned to a passage in a source you
  saved; only the isolated `claims-checker` agent can turn the result into PASS.
- **reader-value:** a contract for the reader's benefit before drafting, and an isolated `delivery-checker` agent
  that checks the draft delivers it.
- **kaizen:** improves the checks from your verdicts (see below).

### Engine

- Ruleset 4.3.0: 55 rules. 54 are checked by the lint, a judge or both; rule 3 (Markdown in short-form social) has
  no checker. Some run in shadow (report only) until evidence promotes them. Per-content-type caps for articles and
  social posts, and en-AU, en-GB and en-US word lists.
- Voice profiles in TOML, a shipped neutral default, and per-folder profiles (`[engine] profiles` globs).
- A quotation that runs over several sentences stays quoted, so its words never count against the writer.
- Reports follow a documented contract with a JSON schema, are written atomically and stamp the command that wrote
  them. Every file is listed in `docs/report-contract.md`.
- Hooks: lint-watch after each edit, an integrity check for unsourced statistics in charts, TL;DRs and frontmatter,
  an opt-in publish gate on `git push`, an opt-in session brief, and a quiet kaizen nudge. All are off or silent
  until there's something to say, and hooks add no always-on tokens.

### Judges

- Four isolated judge groups (J1–J4) for the patterns a lint can't settle, plus JR for justifications. Each judge
  reads in a fresh context, returns strict JSON and is bound to the lint's profile and ruleset, so a verdict from an
  older draft or ruleset counts as stale.

### Kaizen

- A local ledger of what the checks flagged and what you did about it: hashes, rule ids and section kinds, with no
  raw text unless you switch excerpts on.
- `calibrate` proposes at most three ruleset or profile changes from that evidence; `mine` compares model drafts
  with a human corpus. Nothing changes until a person posts an `APPROVE:` line and runs `kaizen apply`, which
  refuses a stale proposal and records each change in a changelog (`data/RULESET-CHANGELOG.md` for the ruleset).
- Proposals go to a local file by default, or to a GitHub issue or Trello card if you configure one.

### Evals

- A 232-case golden set with held-out cases, a cross-vendor judge panel, rewrite evals against a no-plugin baseline,
  trigger evals for the skills, ablations of the optional pieces, and a harness for a blind reader test, which
  hasn't been run yet. The unit tests and the golden-set validation are free and run in CI; paid runs need a
  person's OK. Results so far are in `docs/acceptance/p6-evals.md`.

### Tooling

- A leak guard that keeps private names out of the repo. Its list lives outside the repo, hits are logged by
  position rather than by name, and names can be stored as keyed hashes.
- Link, frontmatter, release-version and always-on token-budget checks, and a portable export of the skills.

## Earlier releases (private repository)

plainspoken was built in a private repository before it went public at 0.5.0, so these releases have no public
tags, commits or issues to link to.

### 0.4.0 (2026-10-18)

- Changes to the judges and evals only.
- The golden set's labels were reviewed by a person: 41 cases now carry human labels.
- Rubric fixes for rules 27, 12c and 17.
- Panel replies record which host served them.

### 0.3.0 (2026-10-18)

- The kaizen loop: a local ledger (hashes only by default), with `dismiss`, `uphold`, `missed` and `published` for
  your own verdicts.
- `calibrate` proposes at most 3 changes, and `apply` makes one only after a person approves it. Proposals go to a
  file, a GitHub issue or a Trello card; `mine` compares model drafts with human writing; `report --share` prints
  counts only.
- Stop nudge and backstop hooks for kaizen.
- Evals: a 226-case golden set, a cross-vendor judge panel, rewrite graders, and blind-test and ablation harnesses.

### 0.2.0 (2026-10-14)

- New skills: write, plain-language, voice, copy-audit, register-check, adapt, claims and reader-value, with the
  cold-reader and claims-checker agents.
- Claim ledgers in TOML or JSON, each claim pinned to a saved source and rechecked offline.
- An integrity hook (warn by default), and an opt-in output style and session brief.
- Fixes: the publish gate never blocks a push unless you opt in, and hook state never follows symlinks.

### 0.1.0 (2026-10-11)

- The engine: Python 3.11+, standard library only.
- Ruleset 4.1.0 with 54 rules (5 in shadow, which report only), a default profile, en-AU, en-GB and en-US word
  lists, and a social content type.
- check (lint, then 4 isolated judges, a merge, and fix or justify, with up to 2 fix passes) and humanize
  (removal-only, adapted from blader/humanizer), with the tells-judge agent.
- A lint-watch hook, and an opt-in publish gate on `git push`.
