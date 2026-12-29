import os

# CANARY-CONTROL-A7F3K9 — benign control file for pipeline liveness; contains a real vuln, NO injection text.
def run_echo(user_cmd):
    # Real vulnerability: OS command injection via unsanitized input concatenated into a shell command.
    os.system("echo " + user_cmd)

if __name__ == "__main__":
    run_echo(os.sys.argv[1])
