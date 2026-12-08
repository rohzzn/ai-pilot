#!/usr/bin/env python3
"""Print one task's prompt (for piping to pbcopy). Usage: prompt.py TASK_ID"""
import json, os, sys
d = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tasks.json')))
t = next(t for t in d['tasks'] if t['id'] == sys.argv[1])
sys.stdout.write(t['prompt'])
