#!/usr/bin/env python3
"""Generate the four-language public guides and standalone offline HTML from one source."""
from pathlib import Path
import html
import json

ROOT = Path(__file__).resolve().parents[1]
LANGS = ['zh-TW', 'zh-CN', 'en', 'ja']
NAMES = {'zh-TW':'繁體中文', 'zh-CN':'简体中文', 'en':'English', 'ja':'日本語'}
D = {
'zh-TW': {
 'title':'Microduck × V7RC 整合', 'install':'安裝指引', 'how':'操作指引', 'overview':'透過 V7RC APP，以 Wi-Fi UDP 控制 Microduck 模擬器，並回傳 640×360 頭部相機影像。包含 SRT 四通道橋接、接收 FPS、雙搖桿、連線 IP／Port 與相機送出影格 HUD。',
 'support':'平台與驗證範圍', 'status':'macOS Apple Silicon 已完成本機與手機控制／影像驗收。Linux 提供原生安裝與啟動，隔離容器測試另列於驗證紀錄；實際桌面、GPU 與手機網路仍待目標機驗收。Windows 11 使用 WSL2 Ubuntu＋WSLg，提供 PowerShell 啟動器；不是原生 Windows robotd，Windows 目標機仍待驗收。',
 'quick':'快速開始', 'fresh':'新環境先完成安裝指引。既有 Louis Mac 環境可執行 scripts/link-workspace 重用同層上游與工具；此命令不適用尚未安裝的全新機器。所有下列相對命令均從整合 Repo 根目錄執行。',
 'two':'保留模擬器終端機，另開第二個終端機啟動橋接。手機與電腦使用同一台 Wi-Fi 路由器；APP 的控制與相機 IP 都填模擬器右上顯示的 IPv4。',
 'settings':'APP 設定與通道', 'ip':'IP 使用目前的 LAN IPv4，不使用固定範例 IP。控制：Wi-Fi UDP／SRT／6188；相機：UDP／8800。1234 是電腦的影像送出來源 Port，不是 APP 設定的目的 Port。',
 'channels':'CH1 左右轉向；CH2 前後；CH3 頭部上下（反相）；CH4 頭部左右。範圍 1000–2000，中立 1500。啟動、失聯或重連後，四通道先回中才會重新啟用控制。',
 'structure':'原始碼與上游', 'deps':'bridge/ 為控制、相機、HUD 與平台共用程式；scripts/ 為安裝及啟動；windows/ 為 WSL 啟動器；tests/ 為測試。upstream-revisions.json 固定上游 commit。上游 Repo、.venv、.tools、.runtime 均不提交；本機依賴可以是 Repo 內的 clone 或連到既有環境的 symlink。上游 runtime 只有兩行啟動補丁；不修改模擬物理或行走策略。',
 'limits':'已知限制', 'limittext':'個人熱點模式曾收不到 iOS 相機訂閱；同一 Wi-Fi 下已驗收正常。低速步行、速度追蹤及直線精度有上游限制，不能以收到 UDP 推定動作精度。CAMERA ON 與 TX FRAMES 代表訂閱有效／主機送出，仍須實際確認 APP 顯示。',
 'links':'文件與測試', 'prereq':'前置條件', 'prereqtext':'建議 Ubuntu 24.04 桌面／WSL2 Ubuntu-24.04；Linux x86_64 或 aarch64。需 Git、curl、C/C++ 工具鏈、CMake、pkg-config、OpenSSL／udev／ALSA 開發套件與 OpenGL／EGL。桌面需要可用的圖形驅動與 DISPLAY／Wayland；無視窗運算仍須依相機需求配置 EGL。這是單機模擬與推論安裝，不是 GPU 訓練環境。',
 'linux':'Linux 安裝', 'apt':'以下系統套件安裝需管理員權限；setup 不會自行執行 sudo，也不會調整防火牆。',
 'clone':'從空環境取得整合 Repo', 'setuptext':'setup 下載專案內 uv 0.13.7、Rust 1.94.1 與 Python 3.12.16，依版本清單 clone 上游並套用補丁，再以上游 uv.lock 安裝依賴。第一次下載與 Rust 編譯可能需較長時間及數 GB 空間。若現有上游 HEAD 不符會停止，不會 reset、覆寫使用者變更或停止其他專案。首次啟動會下載官方策略；網路需能存取 GitHub、Rust、PyPI 與 Hugging Face。',
 'windows':'Windows 11／WSL2 安裝', 'wsltext':'建議 Windows 11 22H2 以上，啟用虛擬化，使用最新 WSL2 與 GPU 驅動。先在管理員 PowerShell 安裝 Ubuntu-24.04，依提示重新啟動，再於 Ubuntu 終端機依 Linux 步驟安裝。Repo 放在 Linux 家目錄，不要共用 Windows 的 Python .venv 或從 /mnt/c 執行。WSLg 提供模擬器視窗。',
 'network':'Windows 手機 UDP 網路', 'nettext':'手機需要能主動連進 WSL。使用 mirrored networking，並在既有 %UserProfile%\\.wslconfig 的 [wsl2] 區段加入設定，保留其他設定。先儲存所有 WSL 工作再執行 wsl --shutdown（會停止所有發行版），然後重開 Ubuntu。若仍被擋，只新增 UDP 6188／8800 的必要規則；不要關閉整個防火牆。',
 'firewall':'Windows 防火牆命令需在管理員 PowerShell 手動執行，僅於尚未有等效規則且目前網路為可信任的 Private profile 時使用。Hyper-V 的 WSL 規則另列；命令不存在時先更新 Windows／WSL。Linux 則依實際啟用的防火牆放行手機到 6188／8800。',
 'ps':'可選的 PowerShell 啟動器', 'pstext':'可從 Windows 可讀到的本 Repo windows/ 目錄執行；LinuxRepo 是 WSL 內的絕對路徑。預設路徑為 Linux 家目錄下的 microduck-v7rc。若多張網卡或 VPN，明確指定手機可達的 Windows LAN IPv4。主要使用方式仍可直接在 Ubuntu 終端機執行兩個 Shell 啟動命令。',
 'mac':'macOS 既有環境', 'mactext':'保留既有工具和上游位置，先連結再執行 setup --check；不需要為本次更新重裝整個環境。空白 Mac 需先安裝 Xcode Command Line Tools，再執行相同 setup。',
 'check':'安裝後檢查', 'checktext':'doctor 顯示平台、對外 IP、IPC socket 與圖形環境。多網卡、VPN 或 WSL 顯示錯誤 IP 時，指定 MICRODUCK_ADVERTISE_IP；這只調整顯示給 APP 的 IP，不會修改路由或防火牆。更換 IP 後，APP 控制與相機都要更新；換手機來源 IP 後重啟橋接。',
 'use':'啟動與連線', 'observe':'開啟模擬器後應站起，主控台顯示 healthy。控制橋接收到有效回中封包後，左上變 LIVE，搖桿反映原始輸入。開啟 APP 相機後 CAMERA ON、PEER 為手機 IP，TX FRAMES 增加。',
 'stop':'停止與無視窗模式', 'stoptext':'橋接終端機 Ctrl-C 會要求中立輸出；模擬器使用 down 或 serve 終端機 Ctrl-C。無視窗且不需要相機時停用 VIDEO；若需要無視窗相機，需自行驗證 EGL／GPU，不能把以下無相機模式當作視訊測試。',
 'trouble':'排查', 'troubles':[
  'WAITING／INPUT EXPIRED：確認控制目的 IP、UDP 6188、SRT 四通道，四軸回中；若更換手機或 Wi-Fi，重啟橋接清除來源鎖定。',
  'CAMERA OFF：確認相機來源 UDP、目的 IP 與 8800，按下影像開啟；查看 .runtime/v7rc-video.json。沒有手機 datagram 表示尚未到接收器；不要把 127.0.0.1 本機測試當成手機連線。',
  'CAMERA ON 但沒圖：檢查 PEER、TX FRAMES、回程 UDP 與 APP 格式；ON 不能單獨代表成功。先使用一般 Wi-Fi，避免 iPhone 自身提供個人熱點。',
  'WSL 收不到：確認 mirrored、Private／Hyper-V 防火牆與手機／電腦同一 LAN；傳統 netsh portproxy 只處理 TCP，不能用來修復此 UDP 串流。',
  '沒有視窗：Linux 確認 DISPLAY／Wayland 及 OpenGL，Windows 確認 WSLg 與驅動；Mac 由腳本選 mjpython。',
  'Port 已使用：先查占用程序，只停止本 Repo 的舊實例；不要全域 pkill 或停止其他專案。'
 ],
 'accept':'驗收清單', 'accepttext':'在目標電腦依序確認：站立／健康 → 四通道回中 → 前後與轉向 → 頭部上下／左右 → 影像與方向 → 關閉再開 → 停止封包後中立保護。記錄 OS、架構、GPU、IP、上游 commit 與實測結果。Linux 容器測試不能替代桌面或手機驗收；Windows 啟動器語法檢查也不能替代真實 WSL 測試。',
 'sources':'來源（查閱日期：2026-11-06）', 'offline':'本頁不需要網路、外部字型或 CDN；外部來源連結除外。', 'copy':'複製命令', 'copied':'已複製', 'copyfail':'請選取命令後手動複製',
},
'zh-CN': {
 'title':'Microduck × V7RC 集成', 'install':'安装指南', 'how':'操作指南', 'overview':'通过 V7RC APP，以 Wi-Fi UDP 控制 Microduck 模拟器，并回传 640×360 头部相机图像。包含 SRT 四通道桥接、接收 FPS、双摇杆、连接 IP／Port 与相机发送帧 HUD。',
 'support':'平台与验证范围', 'status':'macOS Apple Silicon 已完成本机与手机控制／图像验收。Linux 提供原生安装与启动，隔离容器测试见验证记录；实际桌面、GPU 与手机网络仍待目标机验收。Windows 11 使用 WSL2 Ubuntu＋WSLg，提供 PowerShell 启动器；并非原生 Windows robotd，Windows 目标机仍待验收。',
 'quick':'快速开始', 'fresh':'新环境请先完成安装指南。Louis 现有 Mac 环境可执行 scripts/link-workspace 复用同级上游与工具；此命令不适用于尚未安装的新机器。以下相对命令均从集成 Repo 根目录执行。',
 'two':'保持模拟器终端运行，另开第二个终端启动桥接。手机与电脑连接同一台 Wi-Fi 路由器；APP 的控制和相机 IP 均填写模拟器右上显示的 IPv4。',
 'settings':'APP 设置与通道', 'ip':'IP 使用当前 LAN IPv4，不使用固定示例 IP。控制：Wi-Fi UDP／SRT／6188；相机：UDP／8800。1234 是电脑发送图像的源 Port，不是 APP 设置的目标 Port。',
 'channels':'CH1 左右转向；CH2 前后；CH3 头部上下（反相）；CH4 头部左右。范围 1000–2000，中立 1500。启动、失联或重连后，四通道先回中才能重新启用控制。',
 'structure':'源代码与上游', 'deps':'bridge/ 包含控制、相机、HUD 和平台公共程序；scripts/ 包含安装和启动；windows/ 包含 WSL 启动器；tests/ 包含测试。upstream-revisions.json 固定上游 commit。上游 Repo、.venv、.tools、.runtime 均不提交；本机依赖可为 Repo 内 clone 或指向现有环境的 symlink。上游 runtime 只有两行启动补丁，不修改模拟物理或行走策略。',
 'limits':'已知限制', 'limittext':'个人热点模式曾无法收到 iOS 相机订阅；同一 Wi-Fi 下已验收正常。低速步行、速度跟踪和直线精度有上游限制，不能以收到 UDP 推断动作精度。CAMERA ON 和 TX FRAMES 表示订阅有效／主机发送，仍须实际确认 APP 显示。',
 'links':'文档与测试', 'prereq':'前置条件', 'prereqtext':'建议 Ubuntu 24.04 桌面／WSL2 Ubuntu-24.04；Linux x86_64 或 aarch64。需要 Git、curl、C/C++ 工具链、CMake、pkg-config、OpenSSL／udev／ALSA 开发包及 OpenGL／EGL。桌面需要可用的图形驱动和 DISPLAY／Wayland；无窗口计算仍须按相机需求配置 EGL。本安装用于单机模拟与推理，并非 GPU 训练环境。',
 'linux':'Linux 安装', 'apt':'以下系统软件包安装需要管理员权限；setup 不会自行执行 sudo，也不会调整防火墙。',
 'clone':'从新环境获取集成 Repo', 'setuptext':'setup 下载项目内 uv 0.13.7、Rust 1.94.1 和 Python 3.12.16，按版本清单 clone 上游并应用补丁，再按上游 uv.lock 安装依赖。首次下载和 Rust 编译可能耗时较长并占用数 GB。现有上游 HEAD 不匹配时会停止，不会 reset、覆盖用户修改或停止其他项目。首次启动会下载官方策略；网络需能访问 GitHub、Rust、PyPI 和 Hugging Face。',
 'windows':'Windows 11／WSL2 安装', 'wsltext':'建议 Windows 11 22H2 以上，启用虚拟化，使用最新 WSL2 和 GPU 驱动。先在管理员 PowerShell 安装 Ubuntu-24.04，按提示重启，再于 Ubuntu 终端按 Linux 步骤安装。Repo 放在 Linux 家目录，不要共用 Windows Python .venv 或从 /mnt/c 执行。WSLg 提供模拟器窗口。',
 'network':'Windows 手机 UDP 网络', 'nettext':'手机需要能主动连入 WSL。使用 mirrored networking，在现有 %UserProfile%\\.wslconfig 的 [wsl2] 区段加入设置并保留其他配置。先保存所有 WSL 工作，再执行 wsl --shutdown（会停止全部发行版），然后重开 Ubuntu。若仍被阻挡，只添加 UDP 6188／8800 的必要规则，不要关闭整个防火墙。',
 'firewall':'Windows 防火墙命令需在管理员 PowerShell 手动执行，仅在没有等效规则且当前网络是可信任 Private profile 时使用。Hyper-V 的 WSL 规则另列；命令不存在时先更新 Windows／WSL。Linux 则按实际启用的防火墙放行手机至 6188／8800。',
 'ps':'可选 PowerShell 启动器', 'pstext':'可从 Windows 可读的本 Repo windows/ 目录执行；LinuxRepo 是 WSL 内的绝对路径。默认是 Linux 家目录下的 microduck-v7rc。多网卡或 VPN 时请明确指定手机可达的 Windows LAN IPv4。也可直接在 Ubuntu 终端执行两个 Shell 启动命令。',
 'mac':'macOS 现有环境', 'mactext':'保留现有工具和上游位置，先连接再执行 setup --check；本次更新不需要重装环境。新 Mac 需先安装 Xcode Command Line Tools，再执行同一 setup。',
 'check':'安装后检查', 'checktext':'doctor 显示平台、对外 IP、IPC socket 和图形环境。多网卡、VPN 或 WSL 显示错误 IP 时指定 MICRODUCK_ADVERTISE_IP；这只修改给 APP 的显示 IP，不修改路由或防火墙。更换 IP 后，APP 控制和相机都需更新；更换手机来源 IP 后重启桥接。',
 'use':'启动与连接', 'observe':'模拟器开启后应站起，控制台显示 healthy。桥接收到有效回中封包后，左上显示 LIVE，摇杆反映原始输入。开启 APP 相机后 CAMERA ON、PEER 是手机 IP，TX FRAMES 增加。',
 'stop':'停止与无窗口模式', 'stoptext':'桥接终端 Ctrl-C 会请求中立输出；模拟器使用 down 或 serve 终端 Ctrl-C。无窗口且不需要相机时禁用 VIDEO；若需无窗口相机，须自行验证 EGL／GPU，不能将以下无相机模式当作视频测试。',
 'trouble':'故障排查', 'troubles':[
 'WAITING／INPUT EXPIRED：确认控制目标 IP、UDP 6188、SRT 四通道，四轴回中；更换手机或 Wi-Fi 后重启桥接清除来源锁定。',
 'CAMERA OFF：确认相机来源 UDP、目标 IP 和 8800，并开启图像；查看 .runtime/v7rc-video.json。没有手机 datagram 表示尚未到接收器；不要把 127.0.0.1 本机测试当作手机连接。',
 'CAMERA ON 但无图：检查 PEER、TX FRAMES、回程 UDP 与 APP 格式；ON 不能单独代表成功。先使用普通 Wi-Fi，避免 iPhone 自身提供个人热点。',
 'WSL 收不到：确认 mirrored、Private／Hyper-V 防火墙和手机／电脑同一 LAN；传统 netsh portproxy 仅处理 TCP，不能用于修复 UDP 串流。',
 '没有窗口：Linux 检查 DISPLAY／Wayland 与 OpenGL，Windows 检查 WSLg 和驱动；Mac 由脚本选择 mjpython。',
 'Port 被占用：先查询占用进程，仅停止本 Repo 的旧实例；不要全局 pkill 或停止其他项目。'
 ],
 'accept':'验收清单', 'accepttext':'在目标电脑依次确认：站立／健康 → 四通道回中 → 前后和转向 → 头部上下／左右 → 图像与方向 → 关闭后重开 → 停止封包后的中立保护。记录 OS、架构、GPU、IP、上游 commit 和实测结果。Linux 容器测试不替代桌面或手机验收，Windows 启动器语法检查也不替代真实 WSL 测试。',
 'sources':'来源（查询日期：2026-11-06）', 'offline':'本页不依赖网络、外部字体或 CDN，外部来源链接除外。', 'copy':'复制命令', 'copied':'已复制', 'copyfail':'请选中命令后手动复制',
},
'en': {
 'title':'Microduck × V7RC Integration', 'install':'Installation guide', 'how':'How to use', 'overview':'Control the Microduck simulator with the V7RC app over Wi-Fi UDP and stream its 640×360 head camera. Includes a four-channel SRT bridge and an overlay showing input FPS, two joysticks, connection addresses, and camera frame counts.',
 'support':'Platforms and validation', 'status':'macOS Apple Silicon has passed local simulation and phone control/video acceptance. Native Linux setup and launch paths are implemented; isolated container results are reported separately. Desktop graphics, GPU drivers and phone networking still require target-host acceptance. Windows 11 runs the Unix robot stack in WSL2 Ubuntu with WSLg and a PowerShell frontend. This is not native Windows robotd support; real Windows acceptance is pending.',
 'quick':'Quick start', 'fresh':'Complete the installation guide on a new machine. The existing Louis Mac workspace can reuse sibling checkouts and tools with scripts/link-workspace; that command does not install a fresh machine. Run all relative commands below from the integration repository root.',
 'two':'Leave the simulator terminal running and open a second terminal for the bridge. Connect the phone and computer to the same Wi-Fi router. Use the IPv4 address shown in the simulator for both app endpoints.',
 'settings':'App settings and channels', 'ip':'Use the current LAN IPv4 address, not a fixed example address. Control: Wi-Fi UDP / SRT / 6188. Camera: UDP / 8800. Port 1234 is the computer’s outgoing video source port, not the camera destination configured in the app.',
 'channels':'CH1 steering; CH2 forward/reverse; CH3 head pitch (inverted); CH4 head yaw. Range 1000–2000, neutral 1500. All four channels must return to neutral after startup, timeout or reconnection before control is armed again.',
 'structure':'Source and upstream projects', 'deps':'bridge/ contains control, camera, HUD and platform helpers; scripts/ contains setup and launch commands; windows/ contains the WSL frontend; tests/ contains checks. upstream-revisions.json pins upstream commits. Upstream repositories, .venv, .tools and .runtime are excluded from Git. Dependencies may be local clones or symlinks to existing checkouts. Only two upstream runtime launch lines are patched; physics and walking policies are unchanged.',
 'limits':'Known limitations', 'limittext':'iOS camera subscriptions failed when the same iPhone provided Personal Hotspot; video passed on a shared Wi-Fi router. Low-speed walking, velocity tracking and straight-line accuracy have upstream limitations. Receiving UDP does not establish motion accuracy. CAMERA ON and TX FRAMES indicate an active subscription and host transmission; confirm the app display separately.',
 'links':'Guides and tests', 'prereq':'Prerequisites', 'prereqtext':'Recommended target: Ubuntu 24.04 desktop or WSL2 Ubuntu-24.04; Linux x86_64 or aarch64. Requires Git, curl, a C/C++ toolchain, CMake, pkg-config, OpenSSL/udev/ALSA development packages and OpenGL/EGL. Desktop use requires graphics drivers and DISPLAY/Wayland. Headless camera rendering requires a working EGL configuration. This installs single-robot simulation and inference, not a GPU training environment.',
 'linux':'Linux installation', 'apt':'Install these system packages with administrator privileges. The setup program does not run sudo or modify firewall settings.',
 'clone':'Get the integration repository', 'setuptext':'Setup installs project-local uv 0.13.7, Rust 1.94.1 and Python 3.12.16, checks out the upstream commits, applies the launch patch and installs dependencies using the upstream uv.lock. Initial downloads and Rust compilation may take time and several GB. A mismatched existing upstream HEAD stops setup; it never resets a checkout, overwrites user work or stops another project. The first simulator launch downloads official policies. Allow network access to GitHub, Rust, PyPI and Hugging Face.',
 'windows':'Windows 11 / WSL2 installation', 'wsltext':'Use Windows 11 22H2 or later with virtualization enabled, current WSL2 and GPU drivers. Install Ubuntu-24.04 from an administrator PowerShell, reboot if requested, then follow the Linux steps in the Ubuntu terminal. Keep the repository in the Linux home directory, not /mnt/c, and do not reuse a Windows Python .venv. WSLg provides the simulator window.',
 'network':'Phone UDP access to Windows', 'nettext':'The phone must initiate UDP traffic into WSL. Enable mirrored networking by adding the setting to the existing [wsl2] section of %UserProfile%\\.wslconfig, preserving other settings. Save all WSL work before wsl --shutdown (it stops every distribution), then reopen Ubuntu. If necessary, add rules only for UDP 6188/8800; do not disable the firewall.',
 'firewall':'Run Windows firewall commands manually in administrator PowerShell only if equivalent rules do not exist and the current network is a trusted Private profile. A separate WSL Hyper-V rule is included. Update Windows/WSL if its cmdlet is unavailable. On Linux, allow the phone to reach 6188/8800 through whichever firewall is actually enabled.',
 'ps':'Optional PowerShell frontend', 'pstext':'Run it from a Windows-accessible copy of this repository’s windows/ directory. LinuxRepo is an absolute path inside WSL; the default is microduck-v7rc in the Linux home directory. With multiple NICs or VPNs, specify the Windows LAN IPv4 address reachable by the phone. You may instead run both shell launch commands directly in Ubuntu.',
 'mac':'Existing macOS environment', 'mactext':'Keep the installed tools and upstream locations. Link them and run setup --check; reinstalling the environment is unnecessary for this update. On a new Mac, install Xcode Command Line Tools before running the same setup.',
 'check':'Post-install checks', 'checktext':'Doctor reports the platform, advertised IP, IPC socket and display environment. If a VPN, multiple NICs or WSL cause an unsuitable address, set MICRODUCK_ADVERTISE_IP. This changes the address displayed for the app, not routing or firewall rules. Update both app endpoints after an address change. Restart the bridge after the phone’s source IP changes.',
 'use':'Start and connect', 'observe':'The duck should stand up and the console should report healthy. After a valid neutral packet, the overlay shows LIVE and raw joystick movement. Open the app camera: CAMERA ON, a phone PEER address and increasing TX FRAMES indicate host transmission.',
 'stop':'Stop and headless mode', 'stoptext':'Ctrl-C in the bridge requests neutral output. Stop the simulator with down or Ctrl-C in its serve terminal. Disable VIDEO for headless use without a camera. A headless camera needs separately validated EGL/GPU support; the no-camera command below is not a video test.',
 'trouble':'Troubleshooting', 'troubles':[
 'WAITING / INPUT EXPIRED: check the control IP, UDP 6188 and SRT four-channel mode. Center all channels. Restart the bridge after changing phones or networks to clear the source lock.',
 'CAMERA OFF: select UDP camera, check its IP and port 8800, and open video. Inspect .runtime/v7rc-video.json. No phone datagram means none reached the receiver. A 127.0.0.1 test subscription is not a phone connection.',
 'CAMERA ON without a picture: inspect PEER, TX FRAMES, return UDP traffic and app compatibility. ON alone is not acceptance. Use a shared Wi-Fi router rather than having the receiving iPhone provide Personal Hotspot.',
 'WSL receives nothing: check mirrored networking, Private/Hyper-V firewall rules and that both devices share the LAN. Traditional netsh portproxy handles TCP only and cannot forward this UDP stream.',
 'No window: check DISPLAY/Wayland and OpenGL on Linux, WSLg and drivers on Windows. The Mac launcher selects mjpython automatically.',
 'Port in use: identify its owner and stop only this repository’s old instance. Do not use global pkill or stop unrelated projects.'
 ],
 'accept':'Acceptance checklist', 'accepttext':'On the target computer check, in order: standing/health, four-channel neutral, forward/reverse and turns, head pitch/yaw, picture/orientation, close/reopen, and neutral protection after input stops. Record OS, architecture, GPU, IP, upstream commits and observed results. Linux container checks do not replace desktop/phone acceptance; PowerShell parsing does not replace a real WSL run.',
 'sources':'Sources (checked 2026-11-06)', 'offline':'This page needs no network, external fonts or CDN, except when following external source links.', 'copy':'Copy command', 'copied':'Copied', 'copyfail':'Select and copy the command manually',
},
'ja': {
 'title':'Microduck × V7RC 連携', 'install':'インストールガイド', 'how':'操作ガイド', 'overview':'V7RC アプリから Wi-Fi UDP で Microduck シミュレーターを操作し、640×360 の頭部カメラ映像を受信します。SRT 4 チャンネルブリッジ、受信 FPS、左右スティック、接続先 IP／Port、送信フレーム数の HUD を含みます。',
 'support':'対応環境と検証範囲', 'status':'macOS Apple Silicon ではシミュレーション、スマートフォン操作と映像表示を確認済みです。Linux ネイティブの導入・起動処理を実装し、分離コンテナーの試験結果は別途記録します。実機のデスクトップ、GPU、スマートフォン通信は対象 PC での確認が必要です。Windows 11 では WSL2 Ubuntu＋WSLg を使い、PowerShell 起動スクリプトを提供します。Windows ネイティブ版 robotd ではなく、Windows 実機での受け入れ確認は未実施です。',
 'quick':'クイックスタート', 'fresh':'新しい環境では先にインストールガイドを実行してください。Louis の既存 Mac 環境では scripts/link-workspace で同階層の上流 Repo とツールを再利用できます。このコマンドだけでは新規環境を導入できません。以下の相対コマンドは連携 Repo のルートで実行します。',
 'two':'シミュレーターの端末を開いたまま、別の端末でブリッジを起動します。スマートフォンと PC を同じ Wi-Fi ルーターに接続し、アプリの操作とカメラの両方にシミュレーター右上の IPv4 を設定します。',
 'settings':'アプリ設定とチャンネル', 'ip':'固定のサンプル IP ではなく現在の LAN IPv4 を使用します。操作は Wi-Fi UDP／SRT／6188、カメラは UDP／8800 です。1234 は PC の映像送信元 Port で、アプリに設定する宛先 Port ではありません。',
 'channels':'CH1 は旋回、CH2 は前後、CH3 は頭部上下（反転）、CH4 は頭部左右です。範囲 1000–2000、中立 1500。起動、通信断、再接続後は全 4 チャンネルを中立に戻すまで操作を再開しません。',
 'structure':'ソースと上流プロジェクト', 'deps':'bridge/ は操作・カメラ・HUD・共通処理、scripts/ は導入と起動、windows/ は WSL フロントエンド、tests/ は試験です。upstream-revisions.json で上流 commit を固定します。上流 Repo、.venv、.tools、.runtime は Git に含めません。依存先は Repo 内の clone または既存環境への symlink です。上流 runtime の起動部分 2 行のみを変更し、物理モデルや歩行方策は変更しません。',
 'limits':'既知の制限', 'limittext':'受信側 iPhone 自身がインターネット共有を提供する構成ではカメラ購読が届かず、共通 Wi-Fi では映像表示を確認済みです。低速歩行、速度追従、直進精度には上流の制限があります。UDP 受信だけで動作精度は保証できません。CAMERA ON と TX FRAMES は購読と PC の送信を示し、アプリ表示は別途確認します。',
 'links':'資料とテスト', 'prereq':'前提条件', 'prereqtext':'推奨環境は Ubuntu 24.04 デスクトップ／WSL2 Ubuntu-24.04、Linux x86_64 または aarch64 です。Git、curl、C/C++ ツールチェーン、CMake、pkg-config、OpenSSL／udev／ALSA 開発パッケージ、OpenGL／EGL が必要です。GUI にはドライバーと DISPLAY／Wayland、ヘッドレスのカメラ描画には動作する EGL 構成が必要です。単体シミュレーションと推論用であり、GPU 学習環境の導入ではありません。',
 'linux':'Linux への導入', 'apt':'以下のシステムパッケージには管理者権限が必要です。setup は sudo の実行やファイアウォール変更を自動では行いません。',
 'clone':'新規環境への Repo 取得', 'setuptext':'setup はプロジェクト内に uv 0.13.7、Rust 1.94.1、Python 3.12.16 を導入し、上流 commit を取得してパッチを適用し、上流 uv.lock で依存関係を導入します。初回ダウンロードと Rust コンパイルには時間と数 GB の空き容量が必要です。既存の上流 HEAD が異なる場合は停止し、reset、ユーザー変更の上書き、他プロジェクトの停止は行いません。初回起動で公式方策をダウンロードするため、GitHub、Rust、PyPI、Hugging Face への接続が必要です。',
 'windows':'Windows 11／WSL2 への導入', 'wsltext':'Windows 11 22H2 以降で仮想化を有効にし、最新の WSL2 と GPU ドライバーを使用してください。管理者 PowerShell で Ubuntu-24.04 を導入し、必要なら再起動後、Ubuntu 端末で Linux の手順を実行します。Repo は Linux のホームに置き、/mnt/c 上での実行や Windows の Python .venv の共用は避けてください。WSLg が GUI を提供します。',
 'network':'Windows のスマートフォン向け UDP 設定', 'nettext':'スマートフォンから WSL への UDP 接続が必要です。既存の %UserProfile%\\.wslconfig の [wsl2] に mirrored networking を追加し、他の設定を保持します。すべての WSL 作業を保存してから wsl --shutdown を実行（全ディストリビューションが停止）し、Ubuntu を開き直します。必要な場合だけ UDP 6188／8800 の規則を追加し、ファイアウォール全体を無効にしないでください。',
 'firewall':'Windows の規則は同等の規則がなく、信頼できる Private ネットワークの場合に管理者 PowerShell で手動実行します。WSL の Hyper-V 規則も別に示します。コマンドがない場合は Windows／WSL を更新してください。Linux は実際に有効なファイアウォールでスマートフォンから 6188／8800 への接続を許可します。',
 'ps':'任意の PowerShell 起動スクリプト', 'pstext':'Windows から読める本 Repo の windows/ で実行できます。LinuxRepo は WSL 内の絶対パスで、既定は Linux ホーム直下の microduck-v7rc です。複数 NIC や VPN がある場合はスマートフォンから到達できる Windows LAN IPv4 を指定します。Ubuntu 端末で 2 つの Shell コマンドを直接実行する方法も使えます。',
 'mac':'macOS の既存環境', 'mactext':'導入済みツールと上流 Repo の場所を維持し、リンク後に setup --check を実行します。今回の変更のために環境全体を再インストールする必要はありません。新規 Mac は先に Xcode Command Line Tools を導入し、同じ setup を実行します。',
 'check':'導入後の確認', 'checktext':'doctor はプラットフォーム、公開用 IP、IPC socket、描画環境を表示します。VPN、複数 NIC、WSL で IP が適切でない場合は MICRODUCK_ADVERTISE_IP を指定します。表示先 IP だけが変わり、経路やファイアウォールは変更しません。IP 変更後はアプリの操作・カメラ両方を更新し、スマートフォンの送信元 IP 変更後はブリッジを再起動します。',
 'use':'起動と接続', 'observe':'起動後にロボットが立ち、端末に healthy が表示されます。中立パケットの受信後は LIVE となり、スティックは生の入力を示します。アプリで映像を開くと CAMERA ON、スマートフォンの PEER、増加する TX FRAMES で PC の送信を確認できます。',
 'stop':'停止とヘッドレス実行', 'stoptext':'ブリッジ端末の Ctrl-C は中立出力を要求します。シミュレーターは down または serve 端末の Ctrl-C で停止します。カメラ不要のヘッドレス実行では VIDEO を無効にします。ヘッドレス映像には EGL／GPU の個別確認が必要で、以下のカメラなしコマンドは映像試験ではありません。',
 'trouble':'トラブルシューティング', 'troubles':[
 'WAITING／INPUT EXPIRED：宛先 IP、UDP 6188、SRT 4 チャンネルと全軸中立を確認します。端末やネットワーク変更時はブリッジを再起動して送信元ロックを解除します。',
 'CAMERA OFF：カメラを UDP にし、宛先 IP と 8800 を確認して映像を開きます。.runtime/v7rc-video.json を確認し、スマートフォンの datagram がなければ受信側まで届いていません。127.0.0.1 の試験購読はスマートフォン接続ではありません。',
 'CAMERA ON で映像なし：PEER、TX FRAMES、戻りの UDP、アプリ形式を確認します。ON だけで合格とは判定しません。受信 iPhone のインターネット共有ではなく共通 Wi-Fi を使用してください。',
 'WSL に届かない：mirrored、Private／Hyper-V 規則、同じ LAN を確認します。従来の netsh portproxy は TCP 専用で、この UDP ストリームを転送できません。',
 'ウィンドウがない：Linux は DISPLAY／Wayland と OpenGL、Windows は WSLg とドライバーを確認します。Mac はスクリプトが mjpython を選択します。',
 'Port 使用中：使用プロセスを調べ、本 Repo の古いインスタンスだけを停止します。全体への pkill や他プロジェクトの停止は行わないでください。'
 ],
 'accept':'受け入れ確認', 'accepttext':'対象 PC で、起立／health → 全軸中立 → 前後・旋回 → 頭部上下・左右 → 映像と向き → 閉じて再開 → 入力停止後の中立保護を順に確認します。OS、アーキテクチャ、GPU、IP、上流 commit と結果を記録してください。Linux コンテナー試験は GUI／スマートフォン確認の代用ではなく、PowerShell 構文確認も実際の WSL 試験の代用ではありません。',
 'sources':'参照先（確認日：2026-11-06）', 'offline':'外部参照リンクを開く場合を除き、ネットワーク、外部フォント、CDN は不要です。', 'copy':'コマンドをコピー', 'copied':'コピーしました', 'copyfail':'コマンドを選択して手動でコピーしてください',
}}

for _lang, _suffix in {
 'zh-TW': ' 新 Mac 也需要 CMake 與 pkg-config；可在已安裝的 Homebrew 使用 brew install cmake pkg-config。範例 192.168.1.20 與 /home/louis 必須改成自己的 IP 與路徑。',
 'zh-CN': ' 新 Mac 还需要 CMake 和 pkg-config，可用已安装的 Homebrew 执行 brew install cmake pkg-config。示例 192.168.1.20 和 /home/louis 必须替换成自己的 IP 与路径。',
 'en': ' A new Mac also needs CMake and pkg-config; with Homebrew installed, use brew install cmake pkg-config. Replace example 192.168.1.20 and /home/louis with your own IP and path.',
 'ja': ' 新規 Mac には CMake と pkg-config も必要です。Homebrew 導入済みなら brew install cmake pkg-config を実行します。例の 192.168.1.20 と /home/louis は自分の IP とパスに置き換えてください。',
}.items():
    D[_lang]['mactext'] += _suffix

PACKAGE_GUIDE = {
'zh-TW': ('圖形安裝包與桌面啟動', '從 GitHub Release 下載目前版本的未簽署測試版。Mac 使用 macOS 13 以上的 universal DMG；Windows 使用 Windows 11 x64 EXE，內含 .NET 執行環境，模擬器仍在 WSL2 Ubuntu 執行。這是網路安裝程式，第一次需要網路與約 20 GB 可用空間，不是離線的完整模擬器。', 'Mac：開啟 DMG 裡的 Microduck V7RC App，選擇語言並按「檢查環境」。安裝計畫會列出缺少的 Apple 開發工具、Homebrew／CMake／pkg-config，以及固定版本的上游、Rust、Python 與依賴。按「安裝／修復」並確認後才開始下載，請跟著終端機完成系統對話框與密碼操作。程式只在所有步驟成功後寫入完成狀態，並複製 App 到使用者 Applications、建立桌面啟動圖示。', 'Windows：開啟 EXE，先檢查環境並確認安裝。若缺少 WSL／Ubuntu，會請求系統安裝；需要重新開機時請完成後重開安裝程式。先在 Ubuntu 完成一般 Linux 使用者初始化，再按安裝；Linux 系統套件安裝可能要求 sudo 密碼。成功後桌面圖示會啟動模擬器與橋接，不會自動關閉其他 WSL 發行版或修改防火牆。手機連線仍須依前述 mirrored networking 與窄範圍 UDP 規則設定。', '桌面圖示會自動啟動已完成的安裝，並保留終端機顯示下載、編譯與執行訊息。初次安裝會先編譯 runtime 並取得策略；之後可由同一圖示啟動。若研究版或其他程式占用 6188／8800／1234，會停止並提示，不會自動停止別的專案。停止可使用視窗中的「停止模擬器」或關閉啟動終端機。', '目前是未簽署／未公證測試版，系統可能顯示發行者或信任提示；正式部署應使用組織簽章。Mac 預設資料位於 ~/Library/Application Support/MicroduckV7RC；Windows 啟動器位於 %LocalAppData%/Programs/MicroduckV7RC，模擬資料位於 Ubuntu 的 ~/.local/share/microduck-v7rc。版本目錄彼此分開，既有研究 Repo 不會被搬移或覆寫。'),
'zh-CN': ('图形安装包与桌面启动', '从 GitHub Release 下载当前版本的未签名测试版。Mac 使用 macOS 13 以上的 universal DMG，Windows 使用 Windows 11 x64 EXE，内含 .NET 运行时；模拟器仍在 WSL2 Ubuntu 中执行。这是联网安装程序，首次需要网络及约 20 GB 空间，并非完整离线模拟器。', 'Mac：打开 DMG 中的 Microduck V7RC App，选择语言并检查环境。计划会列出缺少的 Apple 开发工具、Homebrew／CMake／pkg-config，以及固定版本的上游、Rust、Python 和依赖。点击安装／修复并确认后才下载，请在终端完成系统对话框和密码操作。全部步骤成功后才写入完成状态，复制 App 到用户 Applications 并创建桌面图标。', 'Windows：打开 EXE，检查环境后确认安装。缺少 WSL／Ubuntu 时会请求系统安装，需要重启时完成后重新打开安装程序。先在 Ubuntu 初始化普通 Linux 用户，再点击安装；Linux 系统软件包可能要求 sudo 密码。成功后桌面图标同时启动模拟器和桥接，不会自动停止其他 WSL 发行版或修改防火墙。手机通信仍需配置上文的 mirrored networking 和必要 UDP 规则。', '桌面图标自动启动已完成的安装，并保留终端显示下载、编译和运行信息。首次安装预编译 runtime 并取得策略；之后由同一图标启动。如果其他程序占用 6188／8800／1234，会提示并停止，不会自动停止其他项目。可点击停止模拟器或关闭启动终端。', '当前为未签名／未公证测试版，系统可能提示发布者或信任问题；正式部署应使用组织签名。Mac 数据默认位于 ~/Library/Application Support/MicroduckV7RC；Windows 启动器位于 %LocalAppData%/Programs/MicroduckV7RC，模拟器位于 Ubuntu ~/.local/share/microduck-v7rc。版本目录分离，现有研究 Repo 不会被移动或覆盖。'),
'en': ('Graphical installers and desktop launcher', 'Download the current unsigned preview from GitHub Releases. Use the universal DMG on macOS 13+, or the self-contained EXE on Windows 11 x64. Windows includes its .NET runtime; the simulator runs inside WSL2 Ubuntu. This is an online installer: initial downloads need internet and roughly 20 GB of free space, not a complete offline simulator bundle.', 'Mac: open Microduck V7RC inside the DMG, select a language and check the environment. The plan lists missing Apple developer tools, Homebrew/CMake/pkg-config, pinned upstreams, Rust, Python and dependencies. Installation starts only after confirming Install / repair. Complete system dialogs and password requests in the terminal. Only successful completion writes a ready receipt, copies the app to the user Applications directory and creates the desktop icon.', 'Windows: open the EXE, inspect the environment and confirm installation. Missing WSL/Ubuntu triggers system installation; if Windows requests a reboot, complete it and reopen the installer. Initialize a normal Linux user in Ubuntu first, then install the simulator; Linux packages may require your sudo password. The desktop icon starts the simulator and bridge after success. The installer does not shut down unrelated WSL distributions or change firewall rules. Configure mirrored networking and the specific UDP rules described above for phone access.', 'The desktop icon automatically launches a completed installation and leaves a terminal showing download/build/runtime output. Initial setup prebuilds the runtime and downloads policies. Ports 6188/8800/1234 are checked before launch: another application using them causes a clear stop, never automatic termination of another project. Use Stop simulator or close the session terminal to stop.', 'This preview has no publisher signature/notarization, so the OS may display trust prompts. Use organizational signing for production deployment. Mac data defaults to ~/Library/Application Support/MicroduckV7RC; the Windows frontend lives in %LocalAppData%/Programs/MicroduckV7RC and simulator data in Ubuntu ~/.local/share/microduck-v7rc. Installations use separate version directories and do not move or overwrite the research workspace.'),
'ja': ('GUI インストーラーと起動アイコン', 'GitHub Release から現在の未署名プレビューを取得します。macOS 13 以降は universal DMG、Windows 11 x64 は .NET 同梱 EXE を使用します。Windows のシミュレーターは WSL2 Ubuntu 内で動作します。初回にネット接続と約 20 GB の空き容量が必要なオンライン導入版で、完全なオフライン配布ではありません。', 'Mac：DMG 内の Microduck V7RC を開き、言語を選んで環境を確認します。必要な Apple 開発ツール、Homebrew／CMake／pkg-config、固定版上流、Rust、Python、依存関係を表示します。導入／修復を選び確認してから取得を開始します。端末でシステムの確認とパスワード入力を行ってください。全手順の成功後だけ完了状態を記録し、ユーザー Applications に App をコピーしてデスクトップアイコンを作成します。', 'Windows：EXE を開き、環境確認後に導入を承認します。WSL／Ubuntu がなければシステム導入を開始します。再起動を求められたら完了後に再度開いてください。Ubuntu で一般 Linux ユーザーの初期設定後、シミュレーターを導入します。Linux パッケージには sudo パスワードが必要な場合があります。成功後はアイコンから本体とブリッジを起動できます。他の WSL を停止したりファイアウォールを自動変更したりしません。スマートフォン通信には前述の mirrored networking と UDP 規則を設定してください。', '導入済みならアイコンから自動起動し、端末に取得・ビルド・実行内容を表示します。初回導入時に runtime のビルドと方策取得を行います。6188／8800／1234 が使用中なら通知して停止し、他プロジェクトを自動停止しません。停止ボタンまたは実行端末を閉じて終了できます。', '未署名／未公証プレビューのため、OS の信頼確認が表示される場合があります。本番配布には組織の署名を使用してください。Mac データは ~/Library/Application Support/MicroduckV7RC、Windows 本体は %LocalAppData%/Programs/MicroduckV7RC、シミュレーターは Ubuntu ~/.local/share/microduck-v7rc に置きます。バージョン別ディレクトリを使い、研究 Repo を移動・上書きしません。')
}

APT = 'sudo apt-get update\nsudo apt-get install -y git curl python3 build-essential cmake pkg-config \\\n  libssl-dev libudev-dev libasound2-dev libgl1 libegl1 libgl1-mesa-dri libglfw3'
CLONE = 'git clone https://github.com/v7rc/microduck-v7rc.git\ncd microduck-v7rc\nscripts/setup --check\nscripts/setup'
START = 'scripts/microduck-sim serve'
BRIDGE = 'scripts/v7rc-bridge'
CHECK = 'scripts/microduck-sim doctor\nmicroduck_rl/.venv/bin/python -m unittest discover -s tests -v'
OVERRIDE = 'MICRODUCK_ADVERTISE_IP=192.168.1.20 scripts/microduck-sim serve'
WSL = 'wsl --install -d Ubuntu-24.04\nwsl --update'
MIRROR = '[wsl2]\nnetworkingMode=mirrored'
FIREWALL = '''New-NetFirewallRule -DisplayName "Microduck V7RC UDP" -Direction Inbound -Action Allow -Protocol UDP -LocalPort 6188,8800 -Profile Private -RemoteAddress LocalSubnet
New-NetFirewallHyperVRule -Name "MicroduckV7RC" -DisplayName "Microduck V7RC WSL" -Direction Inbound -VMCreatorId '{40E0AC32-46A5-438A-A0B2-2B479E8F2E90}' -Protocol UDP -LocalPorts 6188,8800 -Action Allow'''
PS = '.\\microduck-v7rc.ps1 -Action Serve -Distribution Ubuntu-24.04 -LinuxRepo /home/louis/microduck-v7rc -AdvertiseIP 192.168.1.20\n.\\microduck-v7rc.ps1 -Action Bridge -Distribution Ubuntu-24.04 -LinuxRepo /home/louis/microduck-v7rc -AdvertiseIP 192.168.1.20'
STOP = 'scripts/microduck-sim down\nDUCK_SIM_VIEWER=0 MICRODUCK_VIDEO=0 scripts/microduck-sim serve'
SOURCES = [('WSL installation','https://learn.microsoft.com/en-us/windows/wsl/install'),('WSLg','https://learn.microsoft.com/en-us/windows/wsl/tutorials/gui-apps'),('WSL networking / mirrored','https://learn.microsoft.com/en-us/windows/wsl/networking'),('Hyper-V firewall','https://learn.microsoft.com/en-us/windows/security/operating-system-security/network-security/windows-firewall/hyper-v-firewall'),('MuJoCo','https://github.com/google-deepmind/mujoco')]


VERSION = (ROOT/'packaging/version.txt').read_text().strip()
RELEASE = f'https://github.com/v7rc/microduck-v7rc/releases/tag/v{VERSION}'
DOWNLOAD = f'https://github.com/v7rc/microduck-v7rc/releases/download/v{VERSION}'
RELEASE_TEXT = {
    'zh-TW': ('目前版本', '平台', '安裝包', '校驗檔', '下載與安裝', '下載後開啟安裝包，檢查環境並確認安裝；完成後從桌面圖示啟動。Repo 已公開，可直接下載 Release 安裝包，無須登入 GitHub。', 'Mac 已實測單獨更新擬真客廳 II 後，五個場景都能啟動。Windows 安裝包已通過自動測試，完整 WSL2 安裝及手機操作尚待實機驗證。'),
    'zh-CN': ('当前版本', '平台', '安装包', '校验文件', '下载与安装', '下载后打开安装包，检查环境并确认安装；完成后从桌面图标启动。Repo 已公开，可直接下载 Release 安装包，无需登录 GitHub。', 'Mac 实测单独更新拟真客厅 II 后，五个场景均可启动。Windows 安装包已通过自动测试，完整 WSL2 安装和手机操作仍待实机验证。'),
    'en': ('Current version', 'Platform', 'Installer', 'Checksum', 'Download and install', 'Open the downloaded installer, check prerequisites and confirm installation. Launch from the desktop icon after setup completes. This repository is public; Release installers can be downloaded without signing in to GitHub.', 'All five scenes started on Mac after updating Living Room II separately. The Windows installer passed automated tests. Full WSL2 installation and phone control still need verification on Windows hardware.'),
    'ja': ('現在のバージョン', 'プラットフォーム', 'インストーラー', 'チェックサム', 'ダウンロードと導入', '取得したインストーラーを開き、環境を確認して導入を承認してください。完了後はデスクトップアイコンから起動できます。この Repo は公開されており、GitHub にログインせずに Release のインストーラーを取得できます。', 'Mac では Living Room II だけを更新した後も、5つのシーンすべてが起動することを確認しました。Windows 版は自動テストに合格しています。WSL2 へのインストールとスマートフォンでの操作は Windows 実機で未検証です。'),
}


CONSOLE_FEATURES = {
    'zh-TW': ('控制台與操作比較', '從桌面圖示開啟控制台。選擇場景，再選鍵盤、V7RC APP 或自訂 UDP 控制程式。面板可啟動、停止、回到起點，也會顯示手機連線資訊與即時狀態。碼錶可開始、停止、歸零，時間以 `分:秒.毫秒` 同步顯示在面板和模擬器。\n\n控制台從 GitHub Releases 查詢程式、場景、ONNX 步態模型和控制設定。支援 Schema 2 的版本可單獨更新控制設定；單軸和斜推使用各自的右轉曲線。\n\n控制台新增「控制曲線」和「步態模型」選單。在同一場景可選內建曲線、線性曲線或先前下載的設定，也可切換相容的 ONNX 模型。選好後按「啟動」或「回到起點」，面板會顯示實際套用的組合。模擬器左下角會顯示程式版號。Mac 和 Windows 安裝器提供繁體中文、簡體中文、英文和日文選擇；安裝器會記住語言選擇。控制台改用獨立的 MuJoCo 內部連接埠，修正這台 Mac 上自由練習啟動後無法穩定轉向的問題。'),
    'zh-CN': ('控制台与操作对比', '从桌面图标打开控制台，选择场景，再使用键盘、V7RC APP 或自定义 UDP 程序控制。面板支持启动、停止、回到起点、连接状态和同步秒表（`分:秒.毫秒`）。程序、场景、ONNX 模型与控制配置通过 GitHub Releases 更新；支持 Schema 2 的版本可单独更新控制配置。\n\n控制台加入了控制曲线和步态模型下拉菜单。选择后按启动或回到起点，可在同一场景对比内置曲线、线性曲线、已下载配置和兼容的 ONNX 模型。模拟器左下角显示程序版本。Mac 和 Windows 安装程序可切换繁体中文、简体中文、英文和日文，并记住选择。控制台改用独立的 MuJoCo 内部端口，解决在受测 Mac 上自由练习启动后转向不稳定的问题。'),
    'en': ('Console and control comparisons', 'Open the console from the desktop shortcut to choose a scene. Use the keyboard, V7RC app, or your own UDP controller. The console can start, stop, and return the simulator to its starting point, show connection status, and display a stopwatch synchronized with the simulator (`mm:ss.mmm`). GitHub Releases supplies updates for the program, scenes, ONNX models, and control profiles. Versions that support Schema 2 can update control profiles independently.\n\nThe console has separate dropdowns for control curves and gait models. Choose the built-in curve, linear response, a downloaded control profile, or a compatible ONNX model, then start or return to the starting point to compare combinations in the same scene. The simulator shows its program version in the bottom left. Both installers let you choose Traditional Chinese, Simplified Chinese, English, or Japanese and remember that choice. The console uses a separate internal MuJoCo port to resolve inconsistent turning on the tested Mac.'),
    'ja': ('操作パネルと操作感の比較', 'デスクトップのショートカットから操作パネルを開き、シーンを選びます。キーボード、V7RC アプリ、自作の UDP プログラムを使えます。起動・停止・スタート地点への復帰、接続状況、シミュレーターと同期するストップウォッチ（`分:秒.ミリ秒`）を利用できます。アプリ、シーン、ONNX モデル、制御設定の更新には GitHub Releases を使用します。Schema 2 対応版では制御設定だけを更新できます。\n\n操作パネルでは、制御カーブと歩行モデルを個別に選べます。内蔵カーブ、線形カーブ、ダウンロードした設定、対応する ONNX モデルを選び、起動またはスタート地点への復帰を押して同じシーンで比較できます。シミュレーターの左下にアプリのバージョンを表示します。Mac と Windows のインストーラーは繁体字中国語、簡体字中国語、英語、日本語に対応し、選択を記憶します。操作パネルの MuJoCo 内部ポートを分け、検証した Mac で自由練習の旋回が不安定になる問題を解消しました。'),
}


# The optional scene pack is published independently of the program.
SCENE_DOWNLOAD = 'https://github.com/v7rc/microduck-v7rc/releases/download/v0.1.0-preview.13/microduck-scenes-merge.zip'
SCENES = {
    'zh-TW': ('五個內建場景', """從桌面圖示開啟控制台，在「場景」選單選擇下列任一場景，按「啟動」即可。首次使用不必另外下載場景包。

| 場景 | 可以試什麼 |
| --- | --- |
| 自由練習 | 在空地測試前進、轉向及搖桿曲線。 |
| S 型迷宮 | 用頭部相機觀察彎道、死巷與箱子，找出通往終點的路。 |
| 九乘六格迷宮 | 從白色場地左下角的橘色 START 出發，走到右上角的橘色 END。 |
| 客廳探索 | 在 4 × 3 公尺的客廳繞過茶几，尋找球、方塊、剪刀和書本。 |
| 擬真客廳 II | 保留第一版的配置與起點，加入圓角家具、木紋、布料貼圖和燈光，方便比較頭部相機畫面。 |

九乘六格迷宮的牆面中心線間距為 300 mm，牆厚 3 mm、高 400 mm。場地外緣為 2703 × 1803 mm，約 4.87 m²，不含支架與底座。[施工尺寸與牆段座標](docs/microduck/grid-maze-build.md)

### 單獨更新場景

舊版使用者請先將程式更新至 preview.13 或更新版本。停止模擬器，按「檢查更新」，有「場景包」更新時安裝，再重新啟動場景。控制台依場景 ID 合併清單，同 ID 更新、新 ID 加入，其他已安裝的場景會保留。

本次選用的 Schema 2 場景包只含「擬真客廳 II」，內容與 preview.13 內建版相同。可用它驗證獨立更新，不必重裝程式。""", '下載場景包'),
    'zh-CN': ('五个内置场景', """从桌面图标打开控制台，在“场景”菜单中选择以下任一场景，点击“启动”即可。首次使用无需另行下载场景包。

| 场景 | 可以尝试的操作 |
| --- | --- |
| 自由练习 | 在空地上测试前进、转向和摇杆曲线。 |
| S 型迷宫 | 用头部相机观察弯道、死胡同和箱子，找到通往终点的路。 |
| 九乘六格迷宫 | 从白色场地左下角的橙色 START 出发，走到右上角的橙色 END。 |
| 客厅探索 | 在 4 × 3 米的客厅里绕过茶几，寻找球、方块、剪刀和书本。 |
| 拟真客厅 II | 保留第一版的布局和起点，加入圆角家具、木纹、织物贴图和灯光，方便对比头部相机画面。 |

九乘六格迷宫的墙体中心线间距为 300 mm，墙厚 3 mm、高 400 mm。场地外沿尺寸为 2703 × 1803 mm，约 4.87 m²，不含支架和底座。[施工尺寸与墙段坐标（繁体中文）](docs/microduck/grid-maze-build.md)

### 单独更新场景

旧版用户请先将程序更新至 preview.13 或更高版本。停止模拟器，点击“检查更新”，如有“场景包”更新则安装，再重新启动场景。控制台按场景 ID 合并列表，更新同名 ID 的场景，添加新 ID 的场景，保留其他已安装的场景。

本次可选的 Schema 2 场景包仅含“拟真客厅 II”，内容与 preview.13 内置版相同。可用它验证独立更新，无需重装程序。""", '下载场景包'),
    'en': ('Five built-in scenes', """Open the console from the desktop shortcut, select a scene, and click **Start**. All five scenes work without a separate scene download.

| Scene | What to try |
| --- | --- |
| Free practice | Test forward motion, turns, and joystick curves in an open area. |
| S maze | Use the head camera to navigate bends, avoid boxes, and back out of dead ends. |
| 9 × 6 Grid Maze | Cross the white floor from the orange START cell at bottom left to the orange END cell at top right. |
| Living Room | Walk around the coffee table in a 4 × 3 m room and look for balls, blocks, scissors, and books. |
| Living Room II | Compare the same layout and starting position with rounded furniture, wood grain, fabric textures, and new lighting in the head camera view. |

The grid maze has a 300 mm pitch measured between wall centerlines. Walls are 3 mm thick and 400 mm high. The outer footprint is 2703 × 1803 mm (about 4.87 m²), excluding supports and bases. [Dimensions and wall coordinates (Traditional Chinese)](docs/microduck/grid-maze-build.md)

### Update scenes separately

Upgrade the program to preview.13 or later first. Stop the simulator, click **Check for updates**, install the scene pack if offered, and restart the scene. The console matches scenes by ID. It updates matching scenes, adds new ones, and keeps other installed scenes.

The optional Schema 2 pack contains only Living Room II, identical to the version bundled with preview.13. You can use it to test a scene update without reinstalling the program.""", 'Download scene pack'),
    'ja': ('標準搭載の5つのシーン', """デスクトップのショートカットから操作パネルを開き、シーンを選んで「起動」を押します。初回はシーンパックを別途ダウンロードする必要はありません。

| シーン | 試せること |
| --- | --- |
| 自由練習（Free practice） | 広い場所で前進、旋回、ジョイスティックの制御カーブを試せます。 |
| S 字迷路（S maze） | 頭部カメラで曲がり角や行き止まりを確認し、箱を避けてゴールを目指します。 |
| 9 × 6 グリッド迷路（9 × 6 Grid Maze） | 白い床の左下にあるオレンジ色の START から、右上の END まで進みます。 |
| リビングルーム（Living Room） | 4 × 3 m の部屋でローテーブルを回り込み、ボール、積み木、はさみ、本を探します。 |
| リビングルーム II（Living Room II） | 家具の配置と開始位置は初代と同じです。角を丸めた家具、木目、布地の質感、照明の違いを頭部カメラで比較できます。 |

グリッド迷路の壁の中心線間隔は 300 mm、壁の厚さは 3 mm、高さは 400 mm です。外寸は支柱と台座を除いて 2703 × 1803 mm（約 4.87 m²）です。[製作寸法と壁の座標（繁体字中国語）](docs/microduck/grid-maze-build.md)

### シーンだけを更新する

旧版をお使いの場合は、先にプログラムを preview.13 以降に更新してください。シミュレーターを停止し、「更新を確認」を押します。シーンパックの更新があればインストールし、シーンを起動し直します。同じ ID のシーンは更新され、新しい ID のシーンは追加されます。ほかのシーンはそのまま残ります。

今回の任意の Schema 2 パックには、preview.13 に同梱されたものと同じ Living Room II だけが入っています。プログラムを再インストールせずにシーンの更新を試せます。""", 'シーンパックをダウンロード'),
}


PREVIEW_IDS = ('free', 'maze', 'grid-maze', 'living-room', 'living-room-v2')
PREVIEW_TEXT = {
    'zh-TW': ('場景預覽', '模擬器視窗', 'Microduck 頭部相機',
              '左圖是 MuJoCo 視窗截圖，右圖是同一場景透過 UDP 收到的 640 × 360 影像。點選圖片可放大。截圖中的 192.0.2.1 是範例位址，手機連線請使用自己模擬器顯示的 IP。'),
    'zh-CN': ('场景预览', '模拟器窗口', 'Microduck 头部相机',
              '左图是 MuJoCo 窗口截图，右图是同一场景通过 UDP 收到的 640 × 360 图像。点击图片可放大。截图中的 192.0.2.1 是示例地址，手机连接时请使用自己的模拟器显示的 IP。'),
    'en': ('Scene previews', 'Simulator window', 'Microduck head camera',
           'Each pair shows the MuJoCo window on the left and a 640 × 360 frame received over UDP on the right. Click an image to enlarge it. The screenshots use 192.0.2.1 as an example. Connect your phone to the IP shown in your own simulator.'),
    'ja': ('シーンのプレビュー', 'シミュレーター画面', 'Microduck の頭部カメラ',
           '左は MuJoCo の画面、右は同じシーンで UDP 経由で受信した 640 × 360 の映像です。画像をクリックすると拡大できます。画面の 192.0.2.1 は表示例です。スマートフォンにはご自身のシミュレーターに表示された IP アドレスを入力してください。'),
}


def scene_previews(lang, body):
    title, simulator, camera, intro = PREVIEW_TEXT[lang]
    names = [line.split('|')[1].strip() for line in body.splitlines() if line.startswith('| ')][2:]
    if len(names) != len(PREVIEW_IDS):
        raise ValueError(f'Check the scene list for {lang}')
    rows = [f'### {title}', '', intro, '', f'| {simulator} | {camera} |', '| --- | --- |']
    for key, name in zip(PREVIEW_IDS, names):
        cells = []
        for kind, label in [('sim', simulator), ('head', camera)]:
            path = f'docs/images/scenes/{key}-{kind}.jpg'
            if not (ROOT / path).is_file():
                raise FileNotFoundError(path)
            cells.append(f'[![{name} · {label}]({path})]({path})')
        rows.append(f'| **{name}**<br>{cells[0]} | **{name}**<br>{cells[1]} |')
    return '\n'.join(rows)


def scene_section(lang):
    title, body, label = SCENES[lang]
    links = f'[{label}]({SCENE_DOWNLOAD}) · [SHA256]({SCENE_DOWNLOAD}.sha256)'
    return md_block(title, body + '\n\n' + links + '\n\n' + scene_previews(lang, body))


LICENSE_SOURCES = {
    'mujoco': 'https://raw.githubusercontent.com/google-deepmind/mujoco/3.10.0/LICENSE',
    'meshes': 'https://github.com/pollen-robotics/microduck_rl/blob/bae39f5900b318f7e87fc485c30a31213cfa14eb/LICENSE-MODELS.md',
    'policies': 'https://huggingface.co/pollen-robotics/microduck-policies/tree/v8',
}

LICENSING = {
    'zh-TW': (
        '授權與商用',
        'MuJoCo 引擎採 Apache-2.0，允許商用。現有安裝器在安裝時下載 MuJoCo。如果重新封裝或散布 MuJoCo，應隨附授權全文並保留適用的第三方聲明。',
        'Pollen Robotics 指定的 Microduck STL 網格採 CC BY-NC-SA 4.0。商用這些網格須另取得相應授權，或改用具商用授權的素材。',
        '安裝時下載的官方 ONNX 策略權重 microduck-policies v8 在上游標示為 Apache-2.0。其他權重依各自的授權。',
        '本 Repo 自有整合程式與場景的正式授權尚待決定。第三方授權只適用於各自涵蓋的內容。',
    ),
    'zh-CN': (
        '授权与商用',
        'MuJoCo 引擎采用 Apache-2.0，允许商用。现有安装程序在安装时下载 MuJoCo。如果重新打包或分发 MuJoCo，应附上许可证全文并保留适用的第三方声明。',
        'Pollen Robotics 指定的 Microduck STL 网格采用 CC BY-NC-SA 4.0。商用这些网格须另行取得相应授权，或使用具有商用许可的替代素材。',
        '安装时下载的官方 ONNX 策略权重 microduck-policies v8 在上游标注为 Apache-2.0。其他权重遵循各自的许可。',
        '本仓库自有集成代码和场景的正式许可证尚待确定。第三方许可仅适用于各自涵盖的内容。',
    ),
    'en': (
        'Licensing and commercial use',
        'The MuJoCo engine uses Apache-2.0, which permits commercial use. The installer downloads MuJoCo during setup. If you repackage or redistribute MuJoCo, include the full license text and retain applicable third-party notices.',
        'The Microduck STL meshes identified by Pollen Robotics use CC BY-NC-SA 4.0. Obtain separate permission to use those meshes commercially, or use assets licensed for commercial use.',
        'The official ONNX policy weights downloaded at setup, microduck-policies v8, are labeled Apache-2.0 upstream. Other weights follow their own license terms.',
        'A formal license for this repository’s original integration code and scenes is pending. Third-party licenses apply to the material each license covers.',
    ),
    'ja': (
        'ライセンスと商用利用',
        'MuJoCo エンジンは Apache-2.0 で、商用利用が可能です。現行のインストーラーはセットアップ時に MuJoCo を取得します。MuJoCo を再梱包または再配布する場合は、ライセンス全文を同梱し、該当する第三者の告知を保持してください。',
        'Pollen Robotics が指定する Microduck の STL メッシュは CC BY-NC-SA 4.0 です。商用利用するには別途許諾を得るか、商用利用が許可された素材に差し替えてください。',
        'セットアップ時に取得する公式 ONNX 方策の重み microduck-policies v8 は、配布元で Apache-2.0 と表示されています。その他の重みには各配布元のライセンスが適用されます。',
        'このリポジトリ独自の統合コードとシーンの正式なライセンスは未定です。第三者のライセンスは、それぞれが対象とする内容に適用されます。',
    ),
}


def licensing_section(lang):
    title, mujoco, meshes, policies, original = LICENSING[lang]
    components = (
        (mujoco, 'MuJoCo LICENSE', LICENSE_SOURCES['mujoco']),
        (meshes, 'LICENSE-MODELS.md', LICENSE_SOURCES['meshes']),
        (policies, 'microduck-policies v8', LICENSE_SOURCES['policies']),
    )
    lines = [f'- {description} [{label}]({url})' for description, label, url in components]
    lines.append(f'- {original}')
    return md_block(title, '\n'.join(lines))


def release_downloads(lang):
    current, platform, installer, checksum, _, instruction, validation = RELEASE_TEXT[lang]
    text = f'**{current}: `{VERSION}`** · [GitHub Release]({RELEASE})\n\n'
    text += f'| {platform} | {installer} | {checksum} |\n| --- | --- | --- |\n'
    for label, suffix in [('macOS 13+ · Apple Silicon / Intel', 'macOS-universal.dmg'), ('Windows 11 x64 · WSL2 Ubuntu', 'Windows-x64.exe')]:
        name = f'MicroduckV7RC-{VERSION}-{suffix}'
        text += f'| {label} | [{name}]({DOWNLOAD}/{name}) | [SHA256]({DOWNLOAD}/{name}.sha256) |\n'
    return text + f'\n{instruction}\n\n{validation}'


def sections(lang):
    t=D[lang]
    package=PACKAGE_GUIDE[lang]
    return [(package[0], '\n\n'.join(package[1:]), None),
        (t['prereq'],t['prereqtext'],None), (t['linux'],t['apt'],APT),
        (t['clone'],t['setuptext'],CLONE), (t['windows'],t['wsltext'],WSL),
        (t['network'],t['nettext'],MIRROR), (t['network']+' / PowerShell',t['nettext'],'wsl --shutdown'),
        (t['network']+' / Firewall',t['firewall'],FIREWALL), (t['ps'],t['pstext'],PS),
        (t['mac'],t['mactext'],'scripts/link-workspace\nscripts/setup --check'),
        (t['check'],t['checktext'],CHECK+'\n\n'+OVERRIDE)]


def md_block(title,paragraph,code=None):
    return f'## {title}\n\n{paragraph}\n'+ ('\n```\n'+code+'\n```\n' if code else '')+'\n'


def main():
    for lang in LANGS:
        t=D[lang]
        readme='README.md' if lang=='zh-TW' else f'README.{lang}.md'
        nav=' | '.join(f'[{NAMES[k]}]({"README.md" if k=="zh-TW" else "README."+k+".md"})' for k in LANGS)
        text=f'# {t["title"]}\n\n{nav}\n\n{t["overview"]}\n\n'
        text+=md_block(RELEASE_TEXT[lang][4],release_downloads(lang))
        text+=scene_section(lang)
        text+=md_block(*CONSOLE_FEATURES[lang])
        text+=licensing_section(lang)
        text+=md_block(PACKAGE_GUIDE[lang][0],PACKAGE_GUIDE[lang][1])
        text+=md_block(t['support'],t['status'])+md_block(t['quick'],t['fresh'],START)
        text+=t['two']+'\n\n```sh\n'+BRIDGE+'\n```\n\n'+md_block(t['settings'],t['ip']+'\n\n'+t['channels'])+md_block(t['structure'],t['deps'])+md_block(t['limits'],t['limittext'])
        text+=f'## {t["links"]}\n\n- [{t["install"]}](docs/INSTALL.{lang}.md)\n- [{t["how"]} — HTML](docs/how-to.html#{lang})\n- [Validation](docs/validation/2026-11-06-cross-platform.md)\n\n```sh\nmicroduck_rl/.venv/bin/python -m unittest discover -s tests -v\n```\n'
        (ROOT/readme).write_text(text)
        guide=f'# {t["install"]}\n\n'+ ' | '.join(f'[{NAMES[k]}](INSTALL.{k}.md)' for k in LANGS)+'\n\n'+t['status']+'\n\n'
        guide+=md_block(RELEASE_TEXT[lang][4],release_downloads(lang))
        for title,paragraph,code in sections(lang):guide+=md_block(title,paragraph,code)
        guide+=md_block(t['use']+' — 1',t['observe'],START)+md_block(t['use']+' — 2',t['two'],BRIDGE)
        guide+=md_block(t['settings'],t['ip']+'\n\n'+t['channels'])+md_block(t['accept'],t['accepttext'])
        guide+=f'## {t["sources"]}\n\n'+'\n'.join(f'- [{name}]({url})' for name,url in SOURCES)+'\n'
        (ROOT/f'docs/INSTALL.{lang}.md').write_text(guide)
    articles=[]
    for lang in LANGS:
        t=D[lang]
        def block(title,paragraph,code=None):
            value=f'<section><h2>{html.escape(title)}</h2>'+''.join('<p>'+html.escape(p)+'</p>' for p in paragraph.split('\n\n'))
            if code:value+=f'<div class="code"><button class="copy">{html.escape(t["copy"])}</button><pre><code>{html.escape(code)}</code></pre></div>'
            return value+'</section>'
        article=f'<article lang="{lang}" data-lang="{lang}"><header><span class="eyebrow">MICRODUCK × V7RC</span><h1>{html.escape(t["how"])}</h1><p>{html.escape(t["overview"])}</p><p class="note">{html.escape(t["status"])}</p></header>'
        release_heading=html.escape(RELEASE_TEXT[lang][4])
        article+=f'<section><h2>{release_heading}</h2><p>{html.escape(RELEASE_TEXT[lang][0])}: <strong>{VERSION}</strong> · <a href="{RELEASE}">GitHub Release</a></p><ul>'
        for label,suffix in [('macOS 13+ · Apple Silicon / Intel','macOS-universal.dmg'),('Windows 11 x64 · WSL2 Ubuntu','Windows-x64.exe')]:
            name=f'MicroduckV7RC-{VERSION}-{suffix}'
            article+=f'<li>{html.escape(label)}: <a href="{DOWNLOAD}/{name}">{name}</a> · <a href="{DOWNLOAD}/{name}.sha256">SHA256</a></li>'
        article+='</ul><p>'+html.escape(RELEASE_TEXT[lang][5])+'</p><p>'+html.escape(RELEASE_TEXT[lang][6])+'</p></section>'
        article+=block(t['install'],t['fresh'])
        for title,paragraph,code in sections(lang):article+=block(title,paragraph,code)
        article+=block(t['use']+' — 1',t['observe'],START)+block(t['use']+' — 2',t['two'],BRIDGE)
        article+=block(t['settings'],t['ip']+' '+t['channels'])+block(t['stop'],t['stoptext'],STOP)
        article+=f'<section><h2>{html.escape(t["trouble"])}</h2><ul>'+''.join('<li>'+html.escape(item)+'</li>' for item in t['troubles'])+'</ul></section>'
        article+=block(t['accept'],t['accepttext'])+block(t['limits'],t['limittext'])
        article+=f'<section><h2>{html.escape(t["sources"])}</h2><ul>'+''.join(f'<li><a href="{url}">{html.escape(name)}</a></li>' for name,url in SOURCES)+'</ul></section>'
        article+=f'<footer><a href="INSTALL.{lang}.md">{html.escape(t["install"])}</a> · {html.escape(t["offline"])}</footer></article>'
        articles.append(article)
    buttons=''.join(f'<button data-select="{lang}" aria-pressed="false">{NAMES[lang]}</button>' for lang in LANGS)
    styles='''*{box-sizing:border-box}body{margin:0;background:#f3f5f7;color:#192c3c;font:16px/1.8 system-ui,-apple-system,"Segoe UI",sans-serif}nav{position:sticky;top:0;z-index:2;background:#102d3b;padding:12px;display:flex;gap:8px;flex-wrap:wrap;justify-content:center}button{font:inherit;cursor:pointer;border:1px solid #bacbd2;border-radius:6px;padding:6px 14px;background:white;color:#143849}nav button[aria-pressed=true]{background:#b9eee1}main{max-width:960px;margin:auto;padding:24px}header{padding:32px 0 12px}h1{font-size:clamp(28px,5vw,44px);line-height:1.3;margin:12px 0}h2{font-size:23px;margin:0 0 12px}section{padding:26px;background:white;border:1px solid #dbe3e8;border-radius:12px;margin:18px 0}.eyebrow{font-weight:700;letter-spacing:2px;color:#25745f}.note{border-left:4px solid #16866d;padding:12px 18px;background:#e4f5ee}.code{position:relative}pre{overflow:auto;background:#142d3a;color:#eaf7ff;padding:50px 18px 18px;border-radius:8px;font:14px/1.7 ui-monospace,Consolas,monospace}code{white-space:pre}.copy{position:absolute;right:10px;top:8px;font-size:12px;padding:3px 10px}a{color:#126b69;overflow-wrap:anywhere}li{margin-bottom:12px}footer{padding:24px 0;color:#586b78}[hidden]{display:none!important}@media(max-width:600px){main{padding:12px}section{padding:18px}nav button{padding:5px 9px}}@media print{nav,.copy{display:none}body{background:white}section{break-inside:avoid;border-color:#bbb}main{max-width:none;padding:0}a{color:inherit}}'''
    messages={k:{'copied':D[k]['copied'],'failed':D[k]['copyfail']} for k in LANGS}
    script='''const messages=MESSAGES;const languages=Object.keys(messages);let current='zh-TW';function select(lang){if(!languages.includes(lang))lang='zh-TW';current=lang;document.documentElement.lang=lang;document.querySelectorAll('article').forEach(a=>a.hidden=a.dataset.lang!==lang);document.querySelectorAll('[data-select]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.select===lang)));document.title=document.querySelector('article[data-lang="'+lang+'"] h1').textContent+' | Microduck V7RC';}document.querySelectorAll('[data-select]').forEach(b=>b.addEventListener('click',()=>{location.hash=b.dataset.select;select(b.dataset.select);}));addEventListener('hashchange',()=>select(location.hash.slice(1)));document.querySelectorAll('.copy').forEach(b=>b.addEventListener('click',async()=>{const original=b.textContent;try{await navigator.clipboard.writeText(b.parentElement.querySelector('code').textContent);b.textContent=messages[current].copied;}catch{b.textContent=messages[current].failed;}setTimeout(()=>b.textContent=original,2000);}));select(location.hash.slice(1));'''.replace('MESSAGES',json.dumps(messages,ensure_ascii=False))
    page='<!doctype html><html lang="zh-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Microduck V7RC How-To</title><style>'+styles+'</style></head><body><nav aria-label="Language">'+buttons+'</nav><main>'+''.join(articles)+'</main><script>'+script+'</script></body></html>'
    (ROOT/'docs/how-to.html').write_text(page)
    print('Generated 4 READMEs, 4 installation guides and the offline four-language How-To HTML.')

if __name__=='__main__':main()
