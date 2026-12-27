import re,glob,os
from PIL import Image
def edit(f,fn):
    s=open(f,encoding='utf-8').read(); open(f,'w',encoding='utf-8').write(fn(s))
def man(s):
    s=re.sub(r' android:screenOrientation="[^"]*"','',s)
    return re.sub(r'<activity ',r'<activity android:screenOrientation="sensorLandscape" ',s)
edit('d/AndroidManifest.xml',man)
for k,v in dict(background_app='#ff050807',background_bottom_bar='#ff0d1512',background_status_bar='#ff050807',
        background_overlay='#ff15211c',minebutton_color='#ff10b981').items():
    for f in glob.glob('d/res/values*/colors.xml'):
        edit(f,lambda s:re.sub(r'(<color name="%s">)[^<]*'%k,r'\g<1>'+v,s))
for f in glob.glob('d/res/drawable*/ic_pojav_full.*'):
    Image.new('RGBA',(1,1),(0,0,0,0)).save(f)
def btn(i,text,icon,extra):
    return f'<com.kdt.mcgui.LauncherMenuButton android:id="@id/{i}" android:layout_width="0dp" android:layout_height="@dimen/_44sdp" android:text="@string/{text}" android:drawableStart="{icon}" style="@style/LauncherMenuButton.Universal" {extra}/>'
left='app:layout_constraintStart_toStartOf="parent" app:layout_constraintEnd_toStartOf="@id/center_guideline" '
gone=''.join(f'<{t} android:id="@id/{i}" android:layout_width="0dp" android:layout_height="0dp" android:visibility="gone"/>' for i,t in
    [('news_button','com.kdt.mcgui.LauncherMenuButton'),('discord_button','com.kdt.mcgui.LauncherMenuButton'),('open_files_button','com.kdt.mcgui.LauncherMenuButton'),('social_divider','View'),('_background_display_view','View')])
open('d/res/layout/fragment_launcher.xml','w').write(f'''<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android" xmlns:app="http://schemas.android.com/apk/res-auto"
 android:id="@id/fragment_menu_main" android:background="@color/background_app" android:layout_width="match_parent" android:layout_height="match_parent" android:padding="@dimen/_10sdp">
<androidx.constraintlayout.widget.Guideline android:id="@id/center_guideline" android:layout_width="0dp" android:layout_height="0dp" android:orientation="vertical" app:layout_constraintGuide_percent="0.46"/>
<com.kdt.mcgui.mcVersionSpinner android:id="@id/mc_version_spinner" android:layout_width="0dp" android:layout_height="@dimen/_52sdp" android:background="@color/background_bottom_bar" android:drawableEnd="@drawable/spinner_arrow" app:drawableEndPadding="@dimen/_1sdp" app:drawableEndSize="@dimen/padding_heavy" app:drawableStartIntegerScaling="true" app:drawableStartSize="@dimen/_36sdp"
 app:layout_constraintTop_toTopOf="parent" app:layout_constraintStart_toStartOf="parent" app:layout_constraintEnd_toStartOf="@id/edit_profile_button"/>
<ImageButton android:id="@id/edit_profile_button" android:layout_width="@dimen/_52sdp" android:layout_height="@dimen/_52sdp" android:background="@color/background_bottom_bar" android:src="@drawable/ic_edit_profile" app:layout_constraintTop_toTopOf="parent" app:layout_constraintEnd_toStartOf="@id/center_guideline"/>
{btn("custom_control_button","mcl_option_customcontrol","@drawable/ic_menu_custom_controls",left+'app:layout_constraintTop_toBottomOf="@id/mc_version_spinner"')}
{btn("install_jar_button","main_install_jar_file","@drawable/ic_menu_install_jar",left+'app:layout_constraintTop_toBottomOf="@id/custom_control_button"')}
{btn("share_logs_button","main_share_logs","@android:drawable/ic_menu_share",left+'app:layout_constraintTop_toBottomOf="@id/install_jar_button"')}
<com.kdt.mcgui.MineButton android:id="@id/play_button" android:layout_width="0dp" android:layout_height="@dimen/_80sdp" android:layout_marginStart="@dimen/_15sdp" android:text="@string/main_play" android:textAllCaps="true" android:textSize="@dimen/_22sdp"
 app:layout_constraintTop_toTopOf="parent" app:layout_constraintBottom_toBottomOf="parent" app:layout_constraintStart_toEndOf="@id/center_guideline" app:layout_constraintEnd_toEndOf="parent"/>
{gone}
</androidx.constraintlayout.widget.ConstraintLayout>''')
edit('d/apktool.yml',lambda s:re.sub(r'versionCode: .*','versionCode: 9939869',re.sub(r'versionName: .*','versionName: 1.1.0',s)))
