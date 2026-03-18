# Process Report

## Stage 1

Run the command after deleting `script.sh` and checking `my.log`:

    ps aux | grep script.sh

**Example output:**

    root        1192  0.0  0.1  17132  7028 pts/0    S    20:15   0:00 sudo /opt/script.sh
    root        1193  0.0  0.0  17132  2540 pts/1    Ss+  20:15   0:00 sudo /opt/script.sh
    root        1194  0.0  0.0   2800  1920 pts/1    S    20:15   0:00 sh /opt/script.sh
    ubuntu      1559  0.0  0.0   7084  2236 pts/0    S+   20:18   0:00 grep --color=auto script.sh

------------------------------------------------------------------------

## Stage 2

Analyze the output and identify PIDs associated with `script.sh`. Then
inspect the `/proc` directory:

    sudo ls -la /proc/1192/fd/ | grep deleted
    sudo ls -la /proc/1193/fd/ | grep deleted
    sudo ls -la /proc/1194/fd/ | grep deleted

**Example output:**

    lr-x------ 1 root root 64 Mar 18 20:19 10 -> /opt/script.sh (deleted)

------------------------------------------------------------------------

## Stage 3

Read the deleted file descriptor:

    sudo cat /proc/1194/fd/10

**Example output:**

    while true; do
      date >> /opt/my.log
      sleep 1
    done
