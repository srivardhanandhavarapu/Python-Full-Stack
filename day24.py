'''
f=open('new.text')
print(f.read())
f.close()

#Best practice is we will use with statement
with open('new.txt','r')as file:
    print(file)
    print(file.read())

#Writing to a file
#'w' mode will create a new file if not existing,else if already exists
#it will o
g = open('new.txt','w')
print(g)
g.write("Karthik")
g.close()

h = open("Today.txt","w")
h.write("PFS-VSP-OO7 IS GOOD")
h.write("\n They make it as gang")
logs=['\nFirst ID','\nVinay','\nkarthk']
h.writelines(logs)
h.close()
print("Done")

subjects = ['Python','\nSQL','\nAptitude']
with open("qwerty.txt","w") as file:
    file.writelines(subjects)
    #print(file.read()) IO ERROR
#when we use with block,we need not use close()
#Appending to a file -> if file is already existing no change u can add the 
#content,if not new file will be created
with open('today.txt','a') as file:
    file.write("\n Students need to finish last week AI Mock Interview")
    file.writelines(["\n Vijay","\t Kaushik","\t Vinay",
"\n always chatting"])
#print(file.read())

#usecase: Logging System
def log_activity(activity):
    """"User Logs to be stored"""
    try:
    with open('log.txt','a') as log_file:
        log_file.write(activity+'\n')
        log_file.road()#it will get into except block
    except Exception as e:
        print("Error is",e)
    finally:
        print("File Handling is important")
log_activity("Karthik Logged in for AI Mock Interview....")
log_activity("venky is testing his Microphone and Camera")
log_activity("Vinay started his AI Mock Interview")
log_activity("harsha is writing the code")
log_activity("mithu has finished and report created")

#r+ --> read and write -->Preserves the exisitng content(data),
#new writes overwrite the characters from the start of the cursor..
with open('saketh.txt','r+') as file:
    file.write("Testing phase")
    print(file.read())
with open('log.txt','r+') as log_file:
    print(log_file.read())
    log_file.write("End of class")
'''

#Now we will prform write first then read later

with open('log.txt','r+') as log_file:
    log_file.write("PFS-VSP-007")
    print(log_file.read())
##in above case we are performing write frst content is overwritten
#from the start of the cursor and when u read it rmng content will be shown 
#Use case: Modifyng or Updating parts of an exisitng file
