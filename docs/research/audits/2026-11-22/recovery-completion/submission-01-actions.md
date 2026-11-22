2026-11-22T05:37:53.6802913Z Current runner version: '2.338.2'
2026-11-22T05:37:53.6827713Z ##[group]Runner Image Provisioner
2026-11-22T05:37:53.6828540Z Hosted Compute Agent
2026-11-22T05:37:53.6829110Z Version: 20261111.635
2026-11-22T05:37:53.6829757Z Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
2026-11-22T05:37:53.6830473Z Build Date: 2026-11-11T01:49:01Z
2026-11-22T05:37:53.6831202Z Worker ID: {59ccc026-c5a2-4436-b376-e69c4eef99f6}
2026-11-22T05:37:53.6831909Z Region: us-east-1
2026-11-22T05:37:53.6832457Z Cloud: AWS
2026-11-22T05:37:53.6832986Z ##[endgroup]
2026-11-22T05:37:53.6834477Z ##[group]Operating System
2026-11-22T05:37:53.6835404Z Ubuntu
2026-11-22T05:37:53.6835908Z 24.04.5
2026-11-22T05:37:53.6836379Z LTS
2026-11-22T05:37:53.6836899Z ##[endgroup]
2026-11-22T05:37:53.6837415Z ##[group]Runner Image
2026-11-22T05:37:53.6838011Z Image: ubuntu-24.04
2026-11-22T05:37:53.6838544Z Version: 20261116.133.1
2026-11-22T05:37:53.6839865Z Included Software: https://github.com/actions/runner-images/blob/ubuntu24/20261116.133/images/ubuntu/Ubuntu2404-Readme.md
2026-11-22T05:37:53.6841464Z Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu24%2F20261116.133
2026-11-22T05:37:53.6842455Z ##[endgroup]
2026-11-22T05:37:53.6843578Z ##[group]GITHUB_TOKEN Permissions
2026-11-22T05:37:53.6845912Z Contents: read
2026-11-22T05:37:53.6846500Z Metadata: read
2026-11-22T05:37:53.6847122Z ##[endgroup]
2026-11-22T05:37:53.6849277Z Secret source: Actions
2026-11-22T05:37:53.6850249Z Cache mode: write
2026-11-22T05:37:53.6850934Z Prepare workflow directory
2026-11-22T05:37:53.7178445Z Prepare all required actions
2026-11-22T05:37:53.7229993Z Getting action download info
2026-11-22T05:37:53.8744831Z Download action repository 'actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1' (SHA:3d3c42e5aac5ba805825da76410c181273ba90b1)
2026-11-22T05:37:55.4116151Z Complete job name: records
2026-11-22T05:37:55.4842126Z ##[group]Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
2026-11-22T05:37:55.4843626Z with:
2026-11-22T05:37:55.4844411Z   fetch-depth: 0
2026-11-22T05:37:55.4845418Z   persist-credentials: false
2026-11-22T05:37:55.4846394Z   repository: chameleonjp-lab/chameleon_library
2026-11-22T05:37:55.4853087Z   token: ***
2026-11-22T05:37:55.4853829Z   ssh-strict: true
2026-11-22T05:37:55.4854601Z   ssh-user: git
2026-11-22T05:37:55.4855472Z   clean: true
2026-11-22T05:37:55.4856254Z   sparse-checkout-cone-mode: true
2026-11-22T05:37:55.4857169Z   fetch-tags: false
2026-11-22T05:37:55.4857986Z   show-progress: true
2026-11-22T05:37:55.4858760Z   lfs: false
2026-11-22T05:37:55.4859504Z   submodules: false
2026-11-22T05:37:55.4860284Z   set-safe-directory: true
2026-11-22T05:37:55.4861179Z   allow-unsafe-pr-checkout: false
2026-11-22T05:37:55.4862304Z ##[endgroup]
2026-11-22T05:37:59.2007735Z Syncing repository: chameleonjp-lab/chameleon_library
2026-11-22T05:37:59.2009933Z ##[group]Getting Git version info
2026-11-22T05:37:59.2010480Z Working directory is '/home/runner/work/chameleon_library/chameleon_library'
2026-11-22T05:37:59.2011099Z [command]/usr/bin/git version
2026-11-22T05:37:59.4212243Z git version 2.56.1
2026-11-22T05:37:59.4226534Z ##[endgroup]
2026-11-22T05:37:59.4233838Z Temporarily overriding HOME='/home/runner/work/_temp/c6192bc0-a97d-4d89-9811-c51089c49301' before making global git config changes
2026-11-22T05:37:59.4234508Z Adding repository directory to the temporary git global config as a safe directory
2026-11-22T05:37:59.4238227Z [command]/usr/bin/git config --global --add safe.directory /home/runner/work/chameleon_library/chameleon_library
2026-11-22T05:37:59.4609481Z Deleting the contents of '/home/runner/work/chameleon_library/chameleon_library'
2026-11-22T05:37:59.4611021Z ##[group]Determining repository object format
2026-11-22T05:37:59.4612197Z ##[endgroup]
2026-11-22T05:37:59.4612908Z ##[group]Initializing the repository
2026-11-22T05:37:59.4616244Z [command]/usr/bin/git init /home/runner/work/chameleon_library/chameleon_library
2026-11-22T05:37:59.4741028Z hint: Using 'master' as the name for the initial branch. This default branch name
2026-11-22T05:37:59.4741913Z hint: will change to "main" in Git 3.0. To configure the initial branch name
2026-11-22T05:37:59.4742718Z hint: to use in all of your new repositories, which will suppress this warning,
2026-11-22T05:37:59.4743260Z hint: call:
2026-11-22T05:37:59.4743576Z hint:
2026-11-22T05:37:59.4743935Z hint: 	git config --global init.defaultBranch <name>
2026-11-22T05:37:59.4744336Z hint:
2026-11-22T05:37:59.4744907Z hint: Names commonly chosen instead of 'master' are 'main', 'trunk' and
2026-11-22T05:37:59.4745971Z hint: 'development'. The just-created branch can be renamed via this command:
2026-11-22T05:37:59.4746502Z hint:
2026-11-22T05:37:59.4746887Z hint: 	git branch -m <name>
2026-11-22T05:37:59.4747205Z hint:
2026-11-22T05:37:59.4747677Z hint: Disable this message with "git config set advice.defaultBranchName false"
2026-11-22T05:37:59.4749308Z Initialized empty Git repository in /home/runner/work/chameleon_library/chameleon_library/.git/
2026-11-22T05:37:59.4757527Z [command]/usr/bin/git remote add origin https://github.com/chameleonjp-lab/chameleon_library
2026-11-22T05:37:59.4807385Z ##[endgroup]
2026-11-22T05:37:59.4808083Z ##[group]Disabling automatic garbage collection
2026-11-22T05:37:59.4809907Z [command]/usr/bin/git config --local gc.auto 0
2026-11-22T05:37:59.4833293Z ##[endgroup]
2026-11-22T05:37:59.4833923Z ##[group]Setting up auth
2026-11-22T05:37:59.4834405Z Removing SSH command configuration
2026-11-22T05:37:59.4838094Z [command]/usr/bin/git config --local --name-only --get-regexp core\.sshCommand
2026-11-22T05:37:59.4863145Z [command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'core\.sshCommand' && git config --local --unset-all 'core.sshCommand' || :"
2026-11-22T05:37:59.8092307Z Removing HTTP extra header
2026-11-22T05:37:59.8098766Z [command]/usr/bin/git config --local --name-only --get-regexp http\.https\:\/\/github\.com\/\.extraheader
2026-11-22T05:37:59.8126401Z [command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'http\.https\:\/\/github\.com\/\.extraheader' && git config --local --unset-all 'http.https://github.com/.extraheader' || :"
2026-11-22T05:37:59.8275216Z Removing includeIf entries pointing to credentials config files
2026-11-22T05:37:59.8279295Z [command]/usr/bin/git config --local --name-only --get-regexp ^includeIf\.gitdir:
2026-11-22T05:37:59.8303054Z [command]/usr/bin/git submodule foreach --recursive git config --local --show-origin --name-only --get-regexp remote.origin.url
2026-11-22T05:37:59.8452431Z [command]/usr/bin/git config --file /home/runner/work/_temp/git-credentials-baecd0db-0df0-4f43-aa1e-02eb3fccdb64.config http.https://github.com/.extraheader AUTHORIZATION: basic ***
2026-11-22T05:37:59.8479832Z [command]/usr/bin/git config --local includeIf.gitdir:/home/runner/work/chameleon_library/chameleon_library/.git.path /home/runner/work/_temp/git-credentials-baecd0db-0df0-4f43-aa1e-02eb3fccdb64.config
2026-11-22T05:37:59.8501911Z [command]/usr/bin/git config --local includeIf.gitdir:/home/runner/work/chameleon_library/chameleon_library/.git/worktrees/*.path /home/runner/work/_temp/git-credentials-baecd0db-0df0-4f43-aa1e-02eb3fccdb64.config
2026-11-22T05:37:59.8533150Z [command]/usr/bin/git config --local includeIf.gitdir:/github/workspace/.git.path /github/runner_temp/git-credentials-baecd0db-0df0-4f43-aa1e-02eb3fccdb64.config
2026-11-22T05:37:59.8547659Z [command]/usr/bin/git config --local includeIf.gitdir:/github/workspace/.git/worktrees/*.path /github/runner_temp/git-credentials-baecd0db-0df0-4f43-aa1e-02eb3fccdb64.config
2026-11-22T05:37:59.8568619Z ##[endgroup]
2026-11-22T05:37:59.8569180Z ##[group]Fetching the repository
2026-11-22T05:37:59.8573953Z [command]/usr/bin/git -c protocol.version=2 fetch --no-tags --prune --no-recurse-submodules origin +refs/heads/*:refs/remotes/origin/* +refs/tags/*:refs/tags/* +546dc73264fda1d87752f720a34c4959b5bfbbf5:refs/remotes/pull/41/merge
2026-11-22T05:38:01.8671140Z From https://github.com/chameleonjp-lab/chameleon_library
2026-11-22T05:38:01.8672022Z  * [new branch]      docs/chameleon-research-plan-20261120    -> origin/docs/chameleon-research-plan-20261120
2026-11-22T05:38:01.8672532Z  * [new branch]      main                                     -> origin/main
2026-11-22T05:38:01.8673014Z  * [new branch]      maintenance/reconcile-20261121           -> origin/maintenance/reconcile-20261121
2026-11-22T05:38:01.8673629Z  * [new branch]      maintenance/reconcile-merged-20261121    -> origin/maintenance/reconcile-merged-20261121
2026-11-22T05:38:01.8674194Z  * [new branch]      maintenance/research-followup-20261121   -> origin/maintenance/research-followup-20261121
2026-11-22T05:38:01.8674998Z  * [new branch]      maintenance/research-management-20261121 -> origin/maintenance/research-management-20261121
2026-11-22T05:38:01.8675608Z  * [new branch]      research/B00-foundation-20261120         -> origin/research/B00-foundation-20261120
2026-11-22T05:38:01.8676273Z  * [new branch]      research/B01-evolution-distribution-20261121 -> origin/research/B01-evolution-distribution-20261121
2026-11-22T05:38:01.8676979Z  * [new branch]      research/B02-anatomy-20261121            -> origin/research/B02-anatomy-20261121
2026-11-22T05:38:01.8677503Z  * [new branch]      research/B02-followup-20261121           -> origin/research/B02-followup-20261121
2026-11-22T05:38:01.8678085Z  * [new branch]      research/B02-growth-followup-20261121    -> origin/research/B02-growth-followup-20261121
2026-11-22T05:38:01.8678758Z  * [new branch]      research/B02-growth-thesis-20261122      -> origin/research/B02-growth-thesis-20261122
2026-11-22T05:38:01.8679319Z  * [new branch]      research/B03-color-evidence-initial-20261121 -> origin/research/B03-color-evidence-initial-20261121
2026-11-22T05:38:01.8680018Z  * [new branch]      research/B03-color-followup-20261121     -> origin/research/B03-color-followup-20261121
2026-11-22T05:38:01.8680598Z  * [new branch]      research/B03-followup-20261121           -> origin/research/B03-followup-20261121
2026-11-22T05:38:01.8681232Z  * [new branch]      research/B04-followup-20261121           -> origin/research/B04-followup-20261121
2026-11-22T05:38:01.8681951Z  * [new branch]      research/B04-senses-20261121             -> origin/research/B04-senses-20261121
2026-11-22T05:38:01.8682605Z  * [new branch]      research/B04-voucher-recheck-20261122    -> origin/research/B04-voucher-recheck-20261122
2026-11-22T05:38:01.8683183Z  * [new branch]      research/B05-feeding-20261121            -> origin/research/B05-feeding-20261121
2026-11-22T05:38:01.8683687Z  * [new branch]      research/B05-followup-20261121           -> origin/research/B05-followup-20261121
2026-11-22T05:38:01.8684220Z  * [new branch]      research/B06-environment-20261121        -> origin/research/B06-environment-20261121
2026-11-22T05:38:01.8685052Z  * [new branch]      research/B06-thermal-methods-20261122    -> origin/research/B06-thermal-methods-20261122
2026-11-22T05:38:01.8685586Z  * [new branch]      research/B07-behavior-20261121           -> origin/research/B07-behavior-20261121
2026-11-22T05:38:01.8686147Z  * [new branch]      research/B08-life-history-20261121       -> origin/research/B08-life-history-20261121
2026-11-22T05:38:01.8686652Z  * [new branch]      research/B08-sex-methods-20261122        -> origin/research/B08-sex-methods-20261122
2026-11-22T05:38:01.8687176Z  * [new branch]      research/B09-regions-20261121            -> origin/research/B09-regions-20261121
2026-11-22T05:38:01.8687704Z  * [new branch]      research/B09-seasonal-followup-20261122  -> origin/research/B09-seasonal-followup-20261122
2026-11-22T05:38:01.8688256Z  * [new branch]      research/B11-history-20261122            -> origin/research/B11-history-20261122
2026-11-22T05:38:01.8688805Z  * [new branch]      research/B12-culture-20261122            -> origin/research/B12-culture-20261122
2026-11-22T05:38:01.8689346Z  * [new branch]      research/B13-japan-culture-20261122      -> origin/research/B13-japan-culture-20261122
2026-11-22T05:38:01.8690138Z  * [new branch]      research/B14-research-history-20261122   -> origin/research/B14-research-history-20261122
2026-11-22T05:38:01.8690891Z  * [new branch]      research/B15-observation-welfare-20261122 -> origin/research/B15-observation-welfare-20261122
2026-11-22T05:38:01.8691548Z  * [new branch]      research/B16-trade-20261121              -> origin/research/B16-trade-20261121
2026-11-22T05:38:01.8692202Z  * [new branch]      research/B17-conservation-20261122       -> origin/research/B17-conservation-20261122
2026-11-22T05:38:01.8693025Z  * [new branch]      research/B18-synthesis-applications-20261122 -> origin/research/B18-synthesis-applications-20261122
2026-11-22T05:38:01.8693959Z  * [new branch]      research/B19-B10-parallel-audit-20261122 -> origin/research/B19-B10-parallel-audit-20261122
2026-11-22T05:38:01.8694991Z  * [new branch]      research/B19-color-chapters-20261122     -> origin/research/B19-color-chapters-20261122
2026-11-22T05:38:01.8695699Z  * [new branch]      research/B19-intake-20261121             -> origin/research/B19-intake-20261121
2026-11-22T05:38:01.8696439Z  * [new branch]      research/B19-manuscript-expansion-20261121 -> origin/research/B19-manuscript-expansion-20261121
2026-11-22T05:38:01.8697260Z  * [new branch]      research/post37-evidence-book-20261122   -> origin/research/post37-evidence-book-20261122
2026-11-22T05:38:01.8698094Z  * [new branch]      research/reconcile-and-expand-20261122   -> origin/research/reconcile-and-expand-20261122
2026-11-22T05:38:01.8698789Z  * [new branch]      research/recovery-audit-20261122         -> origin/research/recovery-audit-20261122
2026-11-22T05:38:01.8699433Z  * [new ref]         546dc73264fda1d87752f720a34c4959b5bfbbf5 -> pull/41/merge
2026-11-22T05:38:01.8700756Z ##[endgroup]
2026-11-22T05:38:01.8701658Z ##[group]Determining the checkout info
2026-11-22T05:38:01.8702388Z ##[endgroup]
2026-11-22T05:38:01.8702730Z [command]/usr/bin/git sparse-checkout disable
2026-11-22T05:38:01.8753051Z [command]/usr/bin/git config --local --unset-all extensions.worktreeConfig
2026-11-22T05:38:01.8776185Z ##[group]Checking out the ref
2026-11-22T05:38:01.8779326Z [command]/usr/bin/git checkout --progress --force refs/remotes/pull/41/merge
2026-11-22T05:38:02.0851346Z Note: switching to 'refs/remotes/pull/41/merge'.
2026-11-22T05:38:02.0851613Z 
2026-11-22T05:38:02.0851814Z You are in 'detached HEAD' state. You can look around, make experimental
2026-11-22T05:38:02.0852260Z changes and commit them, and you can discard any commits you make in this
2026-11-22T05:38:02.0852677Z state without impacting any branches by switching back to a branch.
2026-11-22T05:38:02.0852938Z 
2026-11-22T05:38:02.0853112Z If you want to create a new branch to retain commits you create, you may
2026-11-22T05:38:02.0853586Z do so (now or later) by using -c with the switch command. Example:
2026-11-22T05:38:02.0853828Z 
2026-11-22T05:38:02.0853963Z   git switch -c <new-branch-name>
2026-11-22T05:38:02.0854105Z 
2026-11-22T05:38:02.0854267Z Or undo this operation with:
2026-11-22T05:38:02.0854394Z 
2026-11-22T05:38:02.0854525Z   git switch -
2026-11-22T05:38:02.0854805Z 
2026-11-22T05:38:02.0855013Z Turn off this advice by setting config variable advice.detachedHead to false
2026-11-22T05:38:02.0855286Z 
2026-11-22T05:38:02.0855561Z HEAD is now at 546dc73 Merge e47035fb6329d29eaa96a4786a649bead48ffdea into 35fce6f3809cfe145c3b3bcf499f910b0931cfc6
2026-11-22T05:38:02.0870790Z ##[endgroup]
2026-11-22T05:38:02.0912978Z [command]/usr/bin/git log -1 --format=%H
2026-11-22T05:38:02.0935287Z 546dc73264fda1d87752f720a34c4959b5bfbbf5
2026-11-22T05:38:02.0940651Z ##[group]Removing auth
2026-11-22T05:38:02.0941112Z Removing SSH command configuration
2026-11-22T05:38:02.0943181Z [command]/usr/bin/git config --local --name-only --get-regexp core\.sshCommand
2026-11-22T05:38:02.0966398Z [command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'core\.sshCommand' && git config --local --unset-all 'core.sshCommand' || :"
2026-11-22T05:38:02.1124182Z Removing HTTP extra header
2026-11-22T05:38:02.1126895Z [command]/usr/bin/git config --local --name-only --get-regexp http\.https\:\/\/github\.com\/\.extraheader
2026-11-22T05:38:02.1149523Z [command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'http\.https\:\/\/github\.com\/\.extraheader' && git config --local --unset-all 'http.https://github.com/.extraheader' || :"
2026-11-22T05:38:02.1296523Z Removing includeIf entries pointing to credentials config files
2026-11-22T05:38:02.1298940Z [command]/usr/bin/git config --local --name-only --get-regexp ^includeIf\.gitdir:
2026-11-22T05:38:02.1321046Z includeif.gitdir:/home/runner/work/chameleon_library/chameleon_library/.git.path
2026-11-22T05:38:02.1321625Z includeif.gitdir:/home/runner/work/chameleon_library/chameleon_library/.git/worktrees/*.path
2026-11-22T05:38:02.1322078Z includeif.gitdir:/github/workspace/.git.path
2026-11-22T05:38:02.1322445Z includeif.gitdir:/github/workspace/.git/worktrees/*.path
2026-11-22T05:38:02.1326828Z [command]/usr/bin/git config --local --get-all includeif.gitdir:/home/runner/work/chameleon_library/chameleon_library/.git.path
2026-11-22T05:38:02.1343854Z /home/runner/work/_temp/git-credentials-baecd0db-0df0-4f43-aa1e-02eb3fccdb64.config
2026-11-22T05:38:02.1351292Z [command]/usr/bin/git config --local --unset includeif.gitdir:/home/runner/work/chameleon_library/chameleon_library/.git.path \/home\/runner\/work\/_temp\/git\-credentials\-baecd0db\-0df0\-4f43\-aa1e\-02eb3fccdb64\.config
2026-11-22T05:38:02.1376277Z [command]/usr/bin/git config --local --get-all includeif.gitdir:/home/runner/work/chameleon_library/chameleon_library/.git/worktrees/*.path
2026-11-22T05:38:02.1398477Z /home/runner/work/_temp/git-credentials-baecd0db-0df0-4f43-aa1e-02eb3fccdb64.config
2026-11-22T05:38:02.1404980Z [command]/usr/bin/git config --local --unset includeif.gitdir:/home/runner/work/chameleon_library/chameleon_library/.git/worktrees/*.path \/home\/runner\/work\/_temp\/git\-credentials\-baecd0db\-0df0\-4f43\-aa1e\-02eb3fccdb64\.config
2026-11-22T05:38:02.1434546Z [command]/usr/bin/git config --local --get-all includeif.gitdir:/github/workspace/.git.path
2026-11-22T05:38:02.1445329Z /github/runner_temp/git-credentials-baecd0db-0df0-4f43-aa1e-02eb3fccdb64.config
2026-11-22T05:38:02.1450869Z [command]/usr/bin/git config --local --unset includeif.gitdir:/github/workspace/.git.path \/github\/runner_temp\/git\-credentials\-baecd0db\-0df0\-4f43\-aa1e\-02eb3fccdb64\.config
2026-11-22T05:38:02.1480639Z [command]/usr/bin/git config --local --get-all includeif.gitdir:/github/workspace/.git/worktrees/*.path
2026-11-22T05:38:02.1565024Z /github/runner_temp/git-credentials-baecd0db-0df0-4f43-aa1e-02eb3fccdb64.config
2026-11-22T05:38:02.1570475Z [command]/usr/bin/git config --local --unset includeif.gitdir:/github/workspace/.git/worktrees/*.path \/github\/runner_temp\/git\-credentials\-baecd0db\-0df0\-4f43\-aa1e\-02eb3fccdb64\.config
2026-11-22T05:38:02.1588870Z [command]/usr/bin/git submodule foreach --recursive git config --local --show-origin --name-only --get-regexp remote.origin.url
2026-11-22T05:38:02.1745880Z Removing credentials config '/home/runner/work/_temp/git-credentials-baecd0db-0df0-4f43-aa1e-02eb3fccdb64.config'
2026-11-22T05:38:02.1747051Z ##[endgroup]
2026-11-22T05:38:02.1899277Z ##[group]Run python3 -m unittest discover -s tests -v
2026-11-22T05:38:02.1899670Z [36;1mpython3 -m unittest discover -s tests -v[0m
2026-11-22T05:38:02.3367725Z shell: /usr/bin/bash -e {0}
2026-11-22T05:38:02.3368051Z ##[endgroup]
2026-11-22T05:38:02.5086409Z test_duplicate_paragraph_identity_in_different_files_is_rejected (test_post37_recount.SelectedManuscriptTests.test_duplicate_paragraph_identity_in_different_files_is_rejected) ... ok
2026-11-22T05:38:02.5088037Z test_duplicated_selected_segment_is_rejected_and_not_double_counted (test_post37_recount.SelectedManuscriptTests.test_duplicated_selected_segment_is_rejected_and_not_double_counted) ... ok
2026-11-22T05:38:02.5090040Z test_explicit_replacement_counts_new_paragraph_once_and_preserves_old (test_post37_recount.SelectedManuscriptTests.test_explicit_replacement_counts_new_paragraph_once_and_preserves_old) ... ok
2026-11-22T05:38:02.5093999Z test_legacy_opening_requires_unique_actual_paragraph (test_post37_recount.SelectedManuscriptTests.test_legacy_opening_requires_unique_actual_paragraph) ... ok
2026-11-22T05:38:02.5095822Z test_missing_evidence_is_rejected (test_post37_recount.SelectedManuscriptTests.test_missing_evidence_is_rejected) ... ok
2026-11-22T05:38:02.5098250Z test_only_mapped_prose_counts_and_acceptance_is_separate (test_post37_recount.SelectedManuscriptTests.test_only_mapped_prose_counts_and_acceptance_is_separate) ... ok
2026-11-22T05:38:02.5099953Z test_replacement_with_missing_new_paragraph_is_rejected (test_post37_recount.SelectedManuscriptTests.test_replacement_with_missing_new_paragraph_is_rejected) ... ok
2026-11-22T05:38:02.5101867Z test_silent_prose_or_hash_changes_are_rejected (test_post37_recount.SelectedManuscriptTests.test_silent_prose_or_hash_changes_are_rejected) ... ok
2026-11-22T05:38:02.5693484Z test_archive_id_style_can_be_declared_without_renumbering_original (test_validate_research.ValidationTests.test_archive_id_style_can_be_declared_without_renumbering_original) ... ok
2026-11-22T05:38:02.6239372Z test_archive_manifest_change_cannot_hide_modified_record (test_validate_research.ValidationTests.test_archive_manifest_change_cannot_hide_modified_record) ... ok
2026-11-22T05:38:02.6779394Z test_broken_relative_link_and_current_legacy_url_are_rejected (test_validate_research.ValidationTests.test_broken_relative_link_and_current_legacy_url_are_rejected) ... ok
2026-11-22T05:38:02.7755432Z test_chapter_figure_ownership_and_next_number_are_checked (test_validate_research.ValidationTests.test_chapter_figure_ownership_and_next_number_are_checked) ... ok
2026-11-22T05:38:02.8718449Z test_chapter_figure_references_cannot_be_missing_or_malformed (test_validate_research.ValidationTests.test_chapter_figure_references_cannot_be_missing_or_malformed) ... ok
2026-11-22T05:38:03.0110277Z test_claim_reference_fields_reject_missing_or_malformed_values (test_validate_research.ValidationTests.test_claim_reference_fields_reject_missing_or_malformed_values) ... ok
2026-11-22T05:38:03.0632675Z test_current_id_reuse_in_followup_is_rejected (test_validate_research.ValidationTests.test_current_id_reuse_in_followup_is_rejected) ... ok
2026-11-22T05:38:03.1153073Z test_cyclic_followup_dependency_is_rejected (test_validate_research.ValidationTests.test_cyclic_followup_dependency_is_rejected) ... ok
2026-11-22T05:38:03.1676560Z test_declared_count_and_next_id_are_checked_against_records (test_validate_research.ValidationTests.test_declared_count_and_next_id_are_checked_against_records) ... ok
2026-11-22T05:38:03.2215176Z test_duplicate_json_key_is_rejected_instead_of_silently_overwritten (test_validate_research.ValidationTests.test_duplicate_json_key_is_rejected_instead_of_silently_overwritten) ... ok
2026-11-22T05:38:03.3600521Z test_every_accepted_question_alias_checks_batch_ownership (test_validate_research.ValidationTests.test_every_accepted_question_alias_checks_batch_ownership) ... ok
2026-11-22T05:38:03.4135742Z test_followup_dependencies_preserve_earlier_snapshot_counts (test_validate_research.ValidationTests.test_followup_dependencies_preserve_earlier_snapshot_counts) ... ok
2026-11-22T05:38:03.5526259Z test_followup_uses_archived_base_count_and_cannot_reissue_archived_id (test_validate_research.ValidationTests.test_followup_uses_archived_base_count_and_cannot_reissue_archived_id) ... ok
2026-11-22T05:38:03.6475165Z test_footnote_text_is_not_a_link_but_its_links_are_checked (test_validate_research.ValidationTests.test_footnote_text_is_not_a_link_but_its_links_are_checked) ... ok
2026-11-22T05:38:03.7076681Z test_frozen_followup_is_not_counted_in_worktree_or_observed_main (test_validate_research.ValidationTests.test_frozen_followup_is_not_counted_in_worktree_or_observed_main) ... ok
2026-11-22T05:38:03.7590432Z test_future_namespace_and_frozen_copy_do_not_create_current_duplicates (test_validate_research.ValidationTests.test_future_namespace_and_frozen_copy_do_not_create_current_duplicates) ... ok
2026-11-22T05:38:03.8111791Z test_historical_url_occurrences_are_counted_even_on_the_same_line (test_validate_research.ValidationTests.test_historical_url_occurrences_are_counted_even_on_the_same_line) ... ok
2026-11-22T05:38:03.8658104Z test_incomplete_questions_cannot_be_marked_research_complete (test_validate_research.ValidationTests.test_incomplete_questions_cannot_be_marked_research_complete) ... ok
2026-11-22T05:38:03.9177633Z test_legacy_followup_order_uses_path_components (test_validate_research.ValidationTests.test_legacy_followup_order_uses_path_components) ... ok
2026-11-22T05:38:03.9710861Z test_legacy_question_alias_is_not_accepted_in_new_records (test_validate_research.ValidationTests.test_legacy_question_alias_is_not_accepted_in_new_records) ... ok
2026-11-22T05:38:04.1543532Z test_main_observation_is_required_consistent_and_available (test_validate_research.ValidationTests.test_main_observation_is_required_consistent_and_available) ... ok
2026-11-22T05:38:04.2099544Z test_management_registry_cannot_double_count_a_question (test_validate_research.ValidationTests.test_management_registry_cannot_double_count_a_question) ... ok
2026-11-22T05:38:04.2623146Z test_manifest_cannot_mask_an_evidence_change (test_validate_research.ValidationTests.test_manifest_cannot_mask_an_evidence_change) ... ok
2026-11-22T05:38:04.3138063Z test_metadata_permission_does_not_allow_scientific_state_changes (test_validate_research.ValidationTests.test_metadata_permission_does_not_allow_scientific_state_changes) ... ok
2026-11-22T05:38:04.3674155Z test_missing_followup_dependency_is_rejected (test_validate_research.ValidationTests.test_missing_followup_dependency_is_rejected) ... ok
2026-11-22T05:38:04.4216806Z test_missing_id_in_verified_archive_is_an_error (test_validate_research.ValidationTests.test_missing_id_in_verified_archive_is_an_error) ... ok
2026-11-22T05:38:04.4744360Z test_missing_reference_is_rejected (test_validate_research.ValidationTests.test_missing_reference_is_rejected) ... ok
2026-11-22T05:38:04.5272608Z test_modified_archived_record_is_not_trusted (test_validate_research.ValidationTests.test_modified_archived_record_is_not_trusted) ... ok
2026-11-22T05:38:04.5883987Z test_observed_legacy_main_counts_combine_verified_archive_and_merged_followup (test_validate_research.ValidationTests.test_observed_legacy_main_counts_combine_verified_archive_and_merged_followup) ... ok
2026-11-22T05:38:04.6424427Z test_proposal_does_not_change_main_question_status (test_validate_research.ValidationTests.test_proposal_does_not_change_main_question_status) ... ok
2026-11-22T05:38:04.6976252Z test_proposed_batch_and_followup_do_not_change_observed_main (test_validate_research.ValidationTests.test_proposed_batch_and_followup_do_not_change_observed_main) ... ok
2026-11-22T05:38:04.8454136Z test_proposed_records_cannot_advance_main_state_counts_or_paths (test_validate_research.ValidationTests.test_proposed_records_cannot_advance_main_state_counts_or_paths) ... ok
2026-11-22T05:38:04.8970684Z test_question_outside_registered_outline_is_rejected (test_validate_research.ValidationTests.test_question_outside_registered_outline_is_rejected) ... ok
2026-11-22T05:38:04.9502713Z test_reviewed_markdown_hash_detects_later_unintended_changes (test_validate_research.ValidationTests.test_reviewed_markdown_hash_detects_later_unintended_changes) ... ok
2026-11-22T05:38:05.1741611Z test_search_candidate_is_validated_and_other_numbering_fields_remain_references (test_validate_research.ValidationTests.test_search_candidate_is_validated_and_other_numbering_fields_remain_references) ... ok
2026-11-22T05:38:05.2275589Z test_search_count_and_next_id_aliases_are_not_silently_ignored (test_validate_research.ValidationTests.test_search_count_and_next_id_aliases_are_not_silently_ignored) ... ok
2026-11-22T05:38:05.3355755Z test_search_records_alias_preserves_frozen_and_observed_main_boundaries (test_validate_research.ValidationTests.test_search_records_alias_preserves_frozen_and_observed_main_boundaries) ... ok
2026-11-22T05:38:05.4336657Z test_search_records_alias_rejects_duplicate_ids_and_nonarray_input (test_validate_research.ValidationTests.test_search_records_alias_rejects_duplicate_ids_and_nonarray_input) ... ok
2026-11-22T05:38:05.5299403Z test_template_chapter_figures_and_existing_batch_figures_keep_their_ids (test_validate_research.ValidationTests.test_template_chapter_figures_and_existing_batch_figures_keep_their_ids) ... ok
2026-11-22T05:38:05.5822292Z test_unapproved_change_to_existing_evidence_is_rejected (test_validate_research.ValidationTests.test_unapproved_change_to_existing_evidence_is_rejected) ... ok
2026-11-22T05:38:05.6777039Z test_unrecognized_followup_shape_is_an_error (test_validate_research.ValidationTests.test_unrecognized_followup_shape_is_an_error) ... ok
2026-11-22T05:38:05.7320407Z test_verified_archive_resolves_reference_without_becoming_current_record (test_validate_research.ValidationTests.test_verified_archive_resolves_reference_without_becoming_current_record) ... ok
2026-11-22T05:38:05.7321105Z 
2026-11-22T05:38:05.7321254Z ----------------------------------------------------------------------
2026-11-22T05:38:05.7321698Z Ran 50 tests in 3.225s
2026-11-22T05:38:05.7321865Z 
2026-11-22T05:38:05.7321984Z OK
2026-11-22T05:38:05.7449237Z ##[group]Run python3 scripts/validate_research.py
2026-11-22T05:38:05.7449633Z [36;1mpython3 scripts/validate_research.py[0m
2026-11-22T05:38:05.7475278Z shell: /usr/bin/bash -e {0}
2026-11-22T05:38:05.7475575Z ##[endgroup]
2026-11-22T05:38:07.8477859Z pass_with_limits: errors=0, warnings=113, JSON=1324
2026-11-22T05:38:07.8478965Z 対象とした機械検査で阻害エラーがないこと。研究完了・科学的正しさ・外部URL到達を意味しません。
2026-11-22T05:38:07.8705338Z Post job cleanup.
2026-11-22T05:38:07.9363823Z [command]/usr/bin/git version
2026-11-22T05:38:07.9392154Z git version 2.56.1
2026-11-22T05:38:07.9415866Z Temporarily overriding HOME='/home/runner/work/_temp/381cc8e9-4db6-4fd0-abdc-16939b3737cb' before making global git config changes
2026-11-22T05:38:07.9416760Z Adding repository directory to the temporary git global config as a safe directory
2026-11-22T05:38:07.9420007Z [command]/usr/bin/git config --global --add safe.directory /home/runner/work/chameleon_library/chameleon_library
2026-11-22T05:38:07.9444502Z Removing SSH command configuration
2026-11-22T05:38:07.9449293Z [command]/usr/bin/git config --local --name-only --get-regexp core\.sshCommand
2026-11-22T05:38:07.9473243Z [command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'core\.sshCommand' && git config --local --unset-all 'core.sshCommand' || :"
2026-11-22T05:38:07.9632710Z Removing HTTP extra header
2026-11-22T05:38:07.9636665Z [command]/usr/bin/git config --local --name-only --get-regexp http\.https\:\/\/github\.com\/\.extraheader
2026-11-22T05:38:07.9661071Z [command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'http\.https\:\/\/github\.com\/\.extraheader' && git config --local --unset-all 'http.https://github.com/.extraheader' || :"
2026-11-22T05:38:07.9826496Z Removing includeIf entries pointing to credentials config files
2026-11-22T05:38:07.9829732Z [command]/usr/bin/git config --local --name-only --get-regexp ^includeIf\.gitdir:
2026-11-22T05:38:07.9850939Z [command]/usr/bin/git submodule foreach --recursive git config --local --show-origin --name-only --get-regexp remote.origin.url
2026-11-22T05:38:08.0121221Z Cleaning up orphan processes

