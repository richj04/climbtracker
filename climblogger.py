import json

#global climbs dict
try:
    with open('climbs.json', 'r') as f:
        climbs = json.load(f)
except FileNotFoundError:
    climbs = {}

def optionScreen():

    print('')
    print('Welcome to climblogger --> Here are available actions: ')
    print('[type 1] Adding new climb')
    print('[type 2] Modify exisiting climb')
    print('[type 3] deleting exisiting climb')
    print('[type 4] displaying all finished climbs')
    print('[type 5] display all current projects')
    
    action = int(input())
    print('')
    
    if action == 1:
        addClimb()
    elif action == 2:
        modifyClimb()
    elif action == 3:
        return
    elif action == 4:
        displayFinishedClimbs()
    elif action == 5:
        displayProjectClimbs()


def addClimb():

    global climbs
    
    name = input('Insert climb name: ')
    grade = int(input('Insert climb grade: '))
    attempts = int(input('Insert current attempts: '))
    has_sent = int(input('insert 1 if you sent, insert 0 if you are still working on it: '))

    project = True

    if has_sent == 1:
        project = False
    
    climbs[name] = {'grade': grade, 'attempts': attempts, 'project': project}

    with open('climbs.json', 'w') as f:
        json.dump(climbs, f)

def displayFinishedClimbs():

    global climbs

    print('These are all climbs you have completed: ')
    
    for name, data in climbs.items():
        if not data['project']:
            print(f'-{name}: Grade: {data['grade']} Attemps: {data['attempts']}')

def displayProjectClimbs():

    global climbs
    
    print('These are your climbing projects: ')

    for name, data in climbs.items():
        if data['project'] is True:
            print(f'-{name}: Grade: {data['grade']} Attemps: {data['attempts']}')


def modifyClimb():

    global climbs
    displayProjectClimbs()
    selection = input('Type exactly which climb you would like to modify: ')

    if selection not in climbs:
        print('climb not found')
        optionScreen()

    newAttempts = int(input('how many more attempts have you put in?: '))
    hasSent = int(input('have you sent this boulder yet? Enter 1 if sent, Enter 0 if still projecting: '))

    isProject = True

    if hasSent == 1:
        climbs[selection]['project'] = False
    
    climbs[selection]['attempts'] = climbs[selection]['attempts'] + newAttempts

    with open('climbs.json', 'w') as f:
        json.dump('climbs',f)
        
    
    optionScreen()



#startup
if not climbs:

    print('It seems like its your first time here, time to go touch some grass!')
    print('')
    optionScreen()

else:

    print('')
    optionScreen()





   
