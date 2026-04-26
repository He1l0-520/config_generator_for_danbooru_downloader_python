#!/bin/bash

# 如果用venv的话请取消这个注释
# source venv/bin/activate

# 填写配置文件的路径
configs=(./config_generator/runtime*.json)

# start和end是配置文件计数，可以用来分批次执行，以免一次性下载太多被网站拒绝
start=1
end=1000

total=$(( end - start + 1 ))
count=0

for ((i=start-1; i<end && i<${#configs[@]}; i++)); do
	
	cfg="${configs[$i]}"
	count=$((count+1))

	printf '\r\033[2K[%d/%d] Running %s\n' "$count" "$total" "$cfg"

	python3 main.py -m file "--file-config-path" "$cfg" 1>&2
done

printf '\n\033[?25h'
