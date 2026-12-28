#!/bin/bash
# Renders the source frames of one or more videos, two shots at a time; finished frames are skipped, so it can be resumed. usage: render.sh <out dir> <scale%> <samples> 1|2|3|4|5|5t|6|6t ... (5t, 6t = the text-heavy shots of videos 5 and 6, best at 78%)
cd "$(dirname "$0")"; O=$1; C=$2; P=$3; shift 3; PY=${PYTHON:-python3}; mkdir -p "$O"
L1="l_watch:0-62:3 l_lobby:0-91:2 l_coast:0-91:2 l_pent:0-93:4 l_aerial:0-61:4 l_desk:0-62:3"
L2="m_laptop:0-61:2 m_work:0-93:2 m_goals:0-92:3 m_read:0-32:3 m_high:0-32:3 m_screen:0-32:3 m_aerial:0-61:4"
L3="r_watch:0-92:3 r_close:0-51:1 r_away:0-42:3 r_window:0-32:2 r_budget:0-32:3 r_phone:0-62:3 r_app:0-22:1 r_down:0-22:1 r_calm:0-54:4 r_desk:0-62:4"
L4="d_night:0-93:4 d_goals:0-32:3 d_check:0-32:3 d_open:0-32:1 d_run:0-32:1 d_read:0-32:3 d_work:0-32:3 d_cal:0-41:2 d_board:0-52:3 d_window:0-93:4"
L5="w_car:0-49:2 w_free:0-109:4 w_office:0-53:3 w_keep:0-47:3 w_sky:0-47:4"
L5t="w_pay:0-10,10-48:3 w_key:0-47:2,19,21 w_balance:0-3:2,3-32,34,38,42 w_bill:0-46:3 w_split:0-13,15-23:3,24-67,70-94:4"
L6="b_buy:0-67:3 b_shop:0-37:1 b_home:0-67:4 b_plan:0-49:3 b_write:0-43:3 b_sun:0-56:4"
L6t="b_raise:0-28,28-94:3 b_bills:0-32,35-45:3 b_bars:0-74,76-84,84-122:3 b_ring:0-32,32-53:3"
for v in "$@"; do k=L$v; printf '%s\n' ${!k}; done | sed 's/:/ /; s/,/ /g' | xargs -P2 -L1 bash -c 'THR=2 '"$PY"' scenes.py $0 '"$O"' '"$C"' '"$P"' $* > '"$O"'/$0.log 2>&1 || echo FAILED $0'; echo RENDERED "$@"
