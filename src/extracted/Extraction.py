import os
import subprocess

def run_command(command):
    print(f"Executing: {command}")
    os.system(command)

def execute_another_script(script_name):
    """Executes another Python script in the same directory after completion."""
    script_path = os.path.join(os.path.dirname(__file__), script_name)

    if os.path.exists(script_path):
        print(f"🔄 Running {script_name} ...")
        subprocess.run(["python3", script_path], check=True)
    else:
        print(f"❌ ERROR: {script_name} not found in the current directory!")

def main_task():
    """Main function that executes a task before calling another script."""
    for cmd in commands:
        run_command(cmd)

    print("All commands executed successfully!")
    print("✅ Main task completed!")
    
    # Call another script after completion
    #execute_another_script("")  


# List of ADB commands to run
commands = [
    "adb shell su -c 'cp -r /data/data/com.android.providers.contacts/databases/calllog.db /sdcard/'",
    "adb shell su -c 'cp -r /data/data/com.google.android.gms/databases/ /sdcard/'",
    "adb shell su -c 'cp -r /data/misc/location/ /sdcard/'",
    "adb shell su -c 'cp -r /data/data/com.whatsapp/databases/location.db /sdcard/location.db'",
    "adb shell su -c 'cp -r /data/media/0/location.db /sdcard/location2.db'",
    "adb shell su -c 'cp -r /data/user_de/0/com.android.providers.telephony/databases/mmssms.db /sdcard/mmssms.db'",
    #"adb shell su -c 'cp -r /data/data/com.android.providers.contacts/databases/calllog.db /sdcard/Medi-Loc/'"
    "adb shell su -c 'tar -cf /sdcard/user_de_0.tar -C /data/user_de 0'",
    "adb shell su -c 'tar -cf /sdcard/data_data.tar /data/data/'",
    "adb shell su -c 'cp -r /data/misc/profiles/cur/0/com.oneplus.simcontacts /sdcard/com.oneplus.simcontacts'",
    "adb shell su -c 'cp -r /data/misc/profiles/cur/0/com.qualcomm.qti.simsettings /sdcard/com.qualcomm.qti.simsettings'",
    "adb shell su -c 'cp -r /data/misc/profiles/ref/com.oneplus.simcontacts /sdcard/com.oneplus_2.simcontacts'",
    "adb shell su -c 'cp -r /data/misc/profiles/ref/com.qualcomm.qti.simsettings /sdcard/com.qualcomm_2.qti.simsettings'",
    "adb shell su -c 'cp -r /data/data/com.oneplus.simcontacts /sdcard/'",
    "adb shell su -c 'cp -r /data/data/com.oneplus.simcontacts/databases/simcontacts /sdcard/",
    "adb shell su -c 'cp -r /data/data/com.oneplus.simcontacts/databases/simcontacts-journal /sdcard/'",
    "adb shell su -c 'cp -r /data/data/net.oneplus.push/shared_prefs/siminfodata0.xml /sdcard/siminfodata0.xml'",
    "adb shell su -c 'cp -r /data/data/com.qualcomm.qti.simsettings /sdcard/com.qualcomm_3.qti.simsettings'",
    "adb shell su -c 'cp -r /data/property/persist.radio.msim.stackid_0 /sdcard/persist.radio.msim.stackid_0'",
    "adb shell su -c 'cp -r /data/property/persist.radio.msim.stackid_1 /sdcard/persist.radio.msim.stackid_1'",
    "adb shell su -c 'cp -r /data/property/persist.radio.ddssim.iccid /sdcard/persist.radio.ddssim.iccid'",
    "adb shell su -c 'cp -r /data/property/persist.radio.ddssim.rat /sdcard/persist.radio.ddssim.rat'",
    "adb shell su -c 'cp -r /data/property/persist.radio.bksim.iccid /sdcard/persist.radio.bksim.iccid'",
    "adb shell su -c 'tar -czf /sdcard/tmpfs_dev.tar.gz /dev'",
    #"adb shell su -c 'tar -czvf /sdcard/tmpfs_mnt.tar.gz /mnt'",
    "adb shell su -c 'tar -czf /sdcard/tmpfs_storage.tar.gz /storage'",
    "adb shell su -c 'tar -czf /sdcard/tmpfs_storage_self.tar.gz /storage/self'",
    "for i in $(seq 0 15); do adb shell su -c 'dd if=/dev/block/ram$i of=/sdcard/ram$i.img bs=65536'; done",
    "adb shell su -c 'cp -r /data/media/0/Android/data/ /sdcard/app_data_backup/'",
    "adb backup -apk -shared -all -f ~/Desktop/Extraction/backup.ab",
    #"adb shell su -c 'cp -r /dev /sdcard/tmpfs_dev/'"
    #"adb shell su -c 'cp -r /mnt /sdcard/tmpfs_mnt'"
    #"adb shell su -c 'cp -r /storage /sdcard/tmpfs_storage'"
    #"adb shell su -c 'cp -r /storage /sdcard/tmpfs_storage'"
    #"adb shell su -c 'cp -r /storage/self /sdcard/tmpfs_storage_self'"
    #"adb shell su -c 'dd if=/dev/block/sde20 of=/sdcard/system.img bs=65536'",
    #"adb shell su -c 'dd if=/dev/block/sde20 of=/sdcard/oneplus_backup.bin bs=1M'",
    "adb shell su -c 'dd if=/dev/block/sde20 of=/sdcard/system.img bs=65536'",      # ext4 -> .img
    #"adb shell su -c 'dd if=/dev/block/dm-0 of=/sdcard/data.img bs=65536'",         # f2fs -> .img
    "adb shell su -c 'dd if=/dev/block/sda3 of=/sdcard/cache.img bs=65536'",        # ext4 -> .img
    "adb shell su -c 'dd if=/dev/block/sda2 of=/sdcard/persist.img bs=65536'",      # ext4 -> .img
    "adb shell su -c 'dd if=/dev/block/sde11 of=/sdcard/firmware.bin bs=65536'",    # vfat -> .bin
    "adb shell su -c 'dd if=/dev/block/sde23 of=/sdcard/bt_firmware.bin bs=65536'", # vfat -> .bin
    "adb shell su -c 'dd if=/dev/block/sde12 of=/sdcard/dsp.img bs=65536'",         # ext4 -> .img
    "adb shell su -c 'dd if=/dev/block/loop0 of=/sdcard/su.img bs=65536'",          # ext4 -> .img

    #"adb shell su -c 'dd if=/dev/block/sde18 of=/sdcard/oneplus_backup2.bin bs=1M'",
    #"adb shell su -c 'dd if=/dev/block/sde21 of=/sdcard/oneplus_backup3.bin bs=1M'",
    #"adb shell su -c 'dd if=/dev/block/sda3 of=/sdcard/oneplus_backup4.bin bs=1M'",
    #"adb shell su -c 'dd if=/dev/block/sda2 of=/sdcard/oneplus_backup5.bin bs=1M'",
    #"adb shell su -c 'dd if=/dev/block/sda15 of=/sdcard/oneplus_backup6.bin bs=1M'",
    "adb shell su -c 'tar -cf /sdcard/whatsapp_backup.tar /data/data/com.whatsapp'",
    "adb shell service call bluetooth_manager 6 > ~/Desktop/Extraction/Bluetooth.txt",
    "adb pull /sdcard/ /Users/deviprasadreddyp/Desktop/Extraction"

    #adb exec-out cat /data/data/com.android.providers.contacts/databases/calllog.db > calllog.db
#adb exec-out cat /data/data/com.google.android.gms/databases/some_database.db > some_database.db
#adb exec-out cat /data/misc/location/location_file > location_file
#adb exec-out cat /data/data/com.whatsapp/databases/location.db > location.db
#adb exec-out cat /data/media/0/location.db > location2.db
#adb exec-out cat /data/user_de/0/com.android.providers.telephony/databases/mmssms.db > mmssms.db
#adb shell su -c 'cat /proc/mounts'
#adb shell su -c 'mount | grep /dev/block'






    #"adb shell su -c 'cp -r /dev /sdcard/tmpfs_dev'",
    #"adb shell su -c 'cp -r /mnt /sdcard/tmpfs_mnt'",
    #"adb shell su -c 'cp -r /storage /sdcard/tmpfs_storage'",
    #"adb shell su -c 'cp -r /storage/self /sdcard/tmpfs_storage_self'",
    #"adb shell su -c 'dd if=/dev/block/sda of=/sdcard/oneplus_backup.bin bs=1M'",
    #"adb shell su -c 'tar -cf /sdcard/whatsapp_backup.tar /data/data/com.whatsapp'",
    #"adb shell service call bluetooth_manager 6",
    #/data/data/com.google.android.gms/databases/
#/data/misc/location/
#/data/data/com.whatsapp/databases/location.db
#/data/media/0/location.db

#/data/data/com.android.providers.contacts/databases/calllog.db

#adb shell su -c "cp /data/data/com.android.providers.contacts/databases/calllog.db /sdcard/"
#adb pull /sdcard/calllog.db ~/Desktop/calllog.db

#/data/user_de/0/com.android.providers.telephony/databases/mmssms.db

#/data/user_de/0/
#data/data/

#adb shell service call bluetooth_manager 6

#/data/misc/profiles/cur/0/com.oneplus.simcontacts
#/data/misc/profiles/cur/0/com.qualcomm.qti.simsettings

#data/misc/profiles/ref/com.oneplus.simcontacts
#/data/misc/profiles/ref/com.qualcomm.qti.simsettings

#/data/data/com.oneplus.simcontacts
#/data/data/com.oneplus.simcontacts/databases/simcontacts
#/data/data/com.oneplus.simcontacts/databases/simcontacts-journal
#/data/data/net.oneplus.push/shared_prefs/siminfodata0.xml
#/data/data/com.qualcomm.qti.simsettings

#/data/property/persist.radio.msim.stackid_0
#/data/property/persist.radio.msim.stackid_1
#/data/property/persist.radio.ddssim.iccid
#/data/property/persist.radio.ddssim.rat
#/data/property/persist.radio.bksim.iccid



#adb shell su -c 'cp -r /dev /sdcard/tmpfs_dev'
#adb shell su -c 'cp -r /mnt /sdcard/tmpfs_mnt'
#adb shell su -c 'cp -r /storage /sdcard/tmpfs_storage'
#adb shell su -c 'cp -r /storage/self /sdcard/tmpfs_storage_self'


#system (/dev/block/sde20) → Stores the Android OS.
#boot (/dev/block/sde18) → Contains the boot image (kernel and ramdisk).
#recovery (/dev/block/sde21) → Contains the recovery partition.
#cache (/dev/block/sda3) → Temporary storage for system updates and app cache.
#persist (/dev/block/sda2)

#dd if=/dev/block/sda of=/sdcard/oneplus_backup.bin bs=1M
#adb s#hell su -c "tar -cf /sdcard/whatsapp_backup.tar /data/data/com.whatsapp”

]

# Execute each command
#for cmd in commands:
    #run_command(cmd)

#print("All commands executed successfully!")
if __name__ == "__main__":
    main_task()
