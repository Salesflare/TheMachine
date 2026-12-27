---
title: 브라우저를 집 인터넷에 연결하기
area: troubleshooting
summary: Tailscale을 사용해 호스팅된 내 Machine의 브라우저가 집 인터넷으로 접속하게 하면 사이트에서 로그인을 허용해요.
code: machine/setup/browser_login.py
site: Tailscale, Sign in to Tailscale, Use this exit node, Open it in Tailscale, Test it, Sign in again, Stop using it, Sign it out of Tailscale too
keywords: tailscale, exit node, home internet, ip address, cloudflare, linkedin
order: 4
translated: edc4c314a1a9e72f
---
LinkedIn, X, Cloudflare 확인 절차가 있는 사이트 같은 곳에서는 클라우드 브라우저의 로그인을 거부할 수 있어요. 설정 페이지에서 Tailscale을 사용해 내 Machine의 브라우저가 집 인터넷으로 접속하게 할 수 있어요. 무료이고 10분 정도 걸리며, 대부분 자동으로 진행돼요.

## 설정하기

1. 설정 페이지에서 내 Machine의 브라우저 아래에 있는 **Tailscale**을 선택하고 **Tailscale에 로그인**을 눌러요. 로그인하거나 무료 계정을 만들어요.
2. 집에서 계속 켜 두는 컴퓨터에 Tailscale을 설치하고, 같은 계정으로 로그인해요. 휴대폰은 사용하지 마세요. 절전 모드로 들어가요.
3. 해당 컴퓨터를 종료 노드로 설정해요. 설정 페이지에 컴퓨터 운영체제에 맞는 메뉴가 표시돼요. Linux에서는 `sudo tailscale set --advertise-exit-node`을 실행해요.
4. **Tailscale에서 열기**를 누르고 허용해요. Machine settings, Edit route settings, Use as exit node, Save 순서로 선택해요. 같은 메뉴에서 Disable key expiry도 선택해요.

설정 페이지에서 각 단계를 자동으로 완료 표시해요. 종료 노드가 하나라면 브라우저가 바로 그 노드를 사용하기 시작해요. 여러 개라면 하나를 선택하고 **이 종료 노드 사용**을 눌러요.

## 확인하기

**테스트**를 눌러요. 페이지에 웹에서 확인되는 브라우저의 위치, 즉 도시와 인터넷 제공업체가 표시돼요.

## 집 컴퓨터가 꺼져 있을 때

그러면 브라우저는 내 Machine에서 바로 인터넷에 접속하고, 컴퓨터를 다시 켜면 집 인터넷을 통해 접속해요. Tailscale에서 로그아웃됐나요? **다시 로그인**을 눌러요. 키 만료를 사용 중지하지 않으면 Tailscale에서 6개월 후 기기에서 로그아웃해요. 설정 페이지에 날짜가 표시돼요.

## 사용 중지하기

**사용 중지**를 누르면 다시 인터넷에 직접 접속해요. **Tailscale에서도 로그아웃**하면 내 Machine의 브라우저도 Tailscale에서 로그아웃돼요. 그러면 Tailscale 관리자 콘솔에 만료됨으로 표시되고, 그곳에서 삭제할 수 있어요.
