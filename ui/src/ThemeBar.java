package com.pechlauncher.ui;
import android.content.*;
import android.graphics.*;
import android.graphics.drawable.*;
import android.text.*;
import android.text.style.ForegroundColorSpan;
import android.util.AttributeSet;
import android.view.*;
import android.widget.*;

/** Theme picker; also paints the home screen. */
public class ThemeBar extends LinearLayout {
  static final int[] COLORS={0xFF12E06A,0xFFFFC21A,0xFF9B45FF,0xFF16CFF5,0xFFFF2D55,0xFF8A93A8};
  final float dp=getResources().getDisplayMetrics().density;
  public ThemeBar(Context c, AttributeSet a){ super(c,a); setGravity(Gravity.CENTER); }
  @Override protected void onAttachedToWindow(){ super.onAttachedToWindow(); post(new Runnable(){ public void run(){ apply(); }}); }
  SharedPreferences prefs(){ return getContext().getSharedPreferences("pech_theme",0); }
  View find(String n){
    String pkg=getResources().getResourcePackageName(getId());
    int id=getResources().getIdentifier(n,"id",pkg);
    return id==0?null:getRootView().findViewById(id);
  }
  GradientDrawable box(int fill,int stroke,float w,float r){
    GradientDrawable g=new GradientDrawable(); g.setColor(fill); g.setStroke((int)(w*dp),stroke); g.setCornerRadius(r*dp); return g;
  }
  void paint(String n,Drawable d){ View v=find(n); if(v!=null){ v.setBackgroundTintList(null); v.setBackground(d);} }
  void apply(){
    final int sel=prefs().getInt("i",0), c=COLORS[sel];
    paint("fragment_menu_main",new Scene(c));
    paint("pech_left",box(0xE6080C10,c,1,12)); paint("pech_right",box(0xE6080C10,c,1,12));
    for(String n:new String[]{"mc_version_spinner","edit_profile_button","custom_control_button","install_jar_button","share_logs_button","pech_settings","pech_accounts"})
      paint(n,box(0xFF111820,(c&0xFFFFFF)|0x66000000,1,8));
    View play=find("play_button");
    if(play!=null){
      GradientDrawable g=box(0,c,3,18);
      g.setOrientation(GradientDrawable.Orientation.TOP_BOTTOM);
      g.setColors(new int[]{mix(c,0xFF000000,.55f),mix(c,0xFF000000,.82f)});
      play.setBackgroundTintList(null); play.setBackground(g); ((TextView)play).setTextColor(Color.WHITE);
    }
    TextView title=(TextView)find("pech_title");
    if(title!=null){ SpannableString s=new SpannableString("PechLauncher"); s.setSpan(new ForegroundColorSpan(c),4,12,0); title.setText(s); }
    TextView ram=(TextView)find("pech_ram");
    if(ram!=null){
      int mb=getContext().getSharedPreferences(getContext().getPackageName()+"_preferences",0).getInt("allocation",0);
      ram.setText(mb>0?"RAM: "+mb+" MB":"RAM: Auto"); ram.setTextColor(c);
    }
    View settings=find("pech_settings");
    if(settings!=null) settings.setOnClickListener(new OnClickListener(){ public void onClick(View v){ View b=find("setting_button"); if(b!=null) b.performClick(); }});
    View acc=find("pech_accounts");
    if(acc!=null) acc.setOnClickListener(new OnClickListener(){ public void onClick(View v){ View a=find("account_spinner"); if(a!=null) a.performClick(); }});
    removeAllViews();
    for(int i=0;i<COLORS.length;i++){
      final int k=i; View v=new View(getContext());
      v.setBackground(box(COLORS[i],i==sel?Color.WHITE:0x44FFFFFF,i==sel?3:1,6));
      v.setContentDescription("Theme "+(i+1));
      v.setOnClickListener(new OnClickListener(){ public void onClick(View x){ prefs().edit().putInt("i",k).apply(); apply(); }});
      LayoutParams p=new LayoutParams((int)(32*dp),(int)(32*dp)); p.setMargins((int)(8*dp),0,(int)(8*dp),0); addView(v,p);
    }
  }
  static int mix(int a,int b,float t){
    return Color.rgb((int)(Color.red(a)*(1-t)+Color.red(b)*t),(int)(Color.green(a)*(1-t)+Color.green(b)*t),(int)(Color.blue(a)*(1-t)+Color.blue(b)*t));
  }
  /** Original generated block landscape. */
  static class Scene extends Drawable {
    final int c; final Paint p=new Paint(); Scene(int c){this.c=c;}
    @Override public void draw(Canvas cv){
      int w=getBounds().width(),h=getBounds().height(),s=Math.max(8,w/48);
      p.setShader(new LinearGradient(0,0,0,h,0xFF0B0718,mix(c,0xFF000000,.7f),Shader.TileMode.CLAMP));
      cv.drawRect(0,0,w,h,p); p.setShader(null);
      java.util.Random r=new java.util.Random(7);
      p.setColor(0x99FFFFFF); for(int i=0;i<40;i++){ int x=r.nextInt(Math.max(1,w)),y=r.nextInt(Math.max(1,h/2)); cv.drawRect(x,y,x+3,y+3,p); }
      for(int layer=0;layer<3;layer++) for(int x=0;x<w;x+=s){
        int top=(int)(h*(.5+layer*.14+.07*Math.sin(x*6.0/w+layer*2)))/s*s;
        p.setColor(mix(c,0xFF000000,.6f+layer*.13f)); cv.drawRect(x,top,x+s-1,h,p);
        p.setColor(mix(c,0xFF000000,.3f+layer*.2f)); cv.drawRect(x,top,x+s-1,top+s/3,p);
      }
    }
    @Override public void setAlpha(int a){} @Override public void setColorFilter(ColorFilter f){} @Override public int getOpacity(){return PixelFormat.OPAQUE;}
  }
}
