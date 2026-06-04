#!/bin/bash

TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")
LOG="/var/log/monitor/health.log"
STATUS="OK"

mkdir -p /var/log/monitor

if ! systemctl is-active --quiet nginx; then
    STATUS="CRITICAL"
    echo "$TIMESTAMP - CRITICAL - Nginx is NOT running" >> $LOG
fi

if ! docker ps | grep -q portfolio; then
    STATUS="CRITICAL"
    echo "$TIMESTAMP - CRITICAL - Flask container is NOT running" >> $LOG
fi

if ! curl -sf http://localhost > /dev/null; then
    STATUS="CRITICAL"
    echo "$TIMESTAMP - CRITICAL - App is NOT responding" >> $LOG
fi

if [ "$STATUS" = "OK" ]; then
    echo "$TIMESTAMP - OK - all systems up" >> $LOG
fi



