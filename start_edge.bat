@echo off
echo Starting Microsoft Edge in Remote Debugging Mode...
start msedge ^
--remote-debugging-port=9222 ^
--user-data-dir="%~dp0edge_profile"