import re
W='xmlns:android="http://schemas.android.com/apk/res/android" xmlns:app="http://schemas.android.com/apk/res-auto"'
def btn(i,t,icon):
    return f'<com.kdt.mcgui.LauncherMenuButton android:id="@id/{i}" android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="1" android:layout_marginTop="4dp" android:text="@string/{t}" android:textSize="12sp" android:drawableStart="{icon}" style="@style/LauncherMenuButton.Universal"/>'
gone=''.join(f'<{t} android:id="@id/{i}" android:layout_width="0dp" android:layout_height="0dp" android:visibility="gone"/>' for i,t in
 [('install_jar_button','com.kdt.mcgui.LauncherMenuButton'),('share_logs_button','com.kdt.mcgui.LauncherMenuButton'),('news_button','com.kdt.mcgui.LauncherMenuButton'),('discord_button','com.kdt.mcgui.LauncherMenuButton'),('open_files_button','com.kdt.mcgui.LauncherMenuButton'),('social_divider','View'),('_background_display_view','View'),('center_guideline','View')])
page=(f'''<?xml version="1.0" encoding="utf-8"?>
<LinearLayout {W} android:id="@id/fragment_menu_main" android:orientation="vertical" android:layout_width="match_parent" android:layout_height="match_parent" android:padding="8dp">
<LinearLayout android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="1">
 <LinearLayout android:id="@+id/pech_left" android:orientation="vertical" android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="3" android:padding="8dp">
  <TextView android:id="@+id/pech_title" android:layout_width="match_parent" android:layout_height="wrap_content" android:textColor="#ffffffff" android:textSize="20sp" android:textStyle="bold"/>
  <com.kdt.mcgui.mcVersionSpinner android:id="@id/mc_version_spinner" android:layout_width="match_parent" android:layout_height="52dp" android:layout_marginTop="6dp" android:drawableEnd="@drawable/spinner_arrow" app:drawableEndPadding="@dimen/_1sdp" app:drawableEndSize="@dimen/padding_heavy" app:drawableStartIntegerScaling="true" app:drawableStartSize="@dimen/_36sdp"/>
  <ImageButton android:id="@id/edit_profile_button" android:layout_width="match_parent" android:layout_height="40dp" android:layout_marginTop="4dp" android:src="@drawable/ic_edit_profile" android:scaleType="centerInside"/>
  {btn("custom_control_button","mcl_option_customcontrol","@drawable/ic_menu_custom_controls")}
 </LinearLayout>
 <FrameLayout android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="4">
  <com.kdt.mcgui.MineButton android:id="@id/play_button" android:layout_width="match_parent" android:layout_height="88dp" android:layout_gravity="bottom" android:layout_margin="12dp" android:text="@string/main_play" android:textAllCaps="true" android:textSize="32sp"/>
 </FrameLayout>
 <LinearLayout android:id="@+id/pech_right" android:orientation="vertical" android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="3" android:padding="8dp">
  <Button android:id="@+id/pech_settings" android:layout_width="match_parent" android:layout_height="48dp" android:text="\u2699  Settings" android:textColor="#ffffffff" android:textAllCaps="false"/>
  <TextView android:id="@+id/pech_ram" android:layout_width="match_parent" android:layout_height="wrap_content" android:gravity="center" android:padding="6dp" android:textStyle="bold"/>
  <Button android:id="@+id/pech_accounts" android:layout_width="match_parent" android:layout_height="48dp" android:layout_marginTop="4dp" android:text="Accounts" android:textColor="#ffffffff" android:textAllCaps="false"/>
 </LinearLayout>
</LinearLayout>
<com.pechlauncher.ui.ThemeBar android:id="@+id/pech_themes" android:layout_width="match_parent" android:layout_height="44dp"/>
{gone}
</LinearLayout>''')
import glob
for f in glob.glob('d/res/layout*/fragment_launcher.xml'): open(f,'w').write(page); print('written',f)
s=open('d/apktool.yml').read()
s=re.sub(r'versionCode: .*','versionCode: 9939871',re.sub(r'versionName: .*','versionName: 1.3.0',s)); open('d/apktool.yml','w').write(s)
