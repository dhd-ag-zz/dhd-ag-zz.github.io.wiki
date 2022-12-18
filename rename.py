import os
import re

with open('map_list.tsv', 'r') as f:
    file_list = dict()
    for line in f:
        # split line into list
        line = line.strip().split('\t')
        # get source and target file names
        file_list[line[1]] = line[0]
print(file_list)
        
# get list of files in current directory
files = os.listdir('.')
# loop through each file
for file in files:
    # re match file name
    match = re.match(r'(.*)(\d{9})\.md', file)
    if match:
        target = match.group(2)
        print(target)
        if target in file_list:
#            print(target,file_list[target])
            os.system('mv {} {}'.format('wiki/'+file_list[target]+'.wiki.md',file))
        else:
            print(file)