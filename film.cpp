// ONE ARC | imagery, lighting, kinetic calligraphy and compositing
#include <bits/stdc++.h>
using namespace std;
constexpr int W=1920,H=816,S=1254,FPS=24;
using byte_t=unsigned char;
struct RGB{
    float r,g,b;
    RGB operator+(RGB a)const{return {r+a.r,g+a.g,b+a.b};}
    RGB operator*(float t)const{return {r*t,g*t,b*t};}
};
const RGB gold{255,158,54},white{255,244,217},ink{4,12,22};
using V=complex<float>;
float sat(float x){return clamp(x,0.f,1.f);}
float sq(float x){return x*x;}
float ease(float x){x=sat(x);return x*x*(3-2*x);}
float window(float t,float a,float b,float d){return ease((t-a)/d)*ease((b-t)/d);}
float hash1(unsigned x){
    x^=x>>16;x*=0x7feb352dU;x^=x>>15;x*=0x846ca68bU;x^=x>>16;
    return x*2.3283064e-10f;
}
template<class T>T mix(T a,T b,float q){return a*(1-q)+b*q;}
struct Mask{int w,h;vector<byte_t> a;};
Mask typeface[19];
byte_t plates[6][S*S*3],out[W*H*3];
RGB frame[W*H];
float field[512*512];
float noise(float x,float y){
    int u=int(x+8192),v=int(y+8192);
    float a=x+8192-u,b=y+8192-v;
    int i=(u&511),j=(u+1)&511,k=(v&511)*512,l=((v+1)&511)*512;
    return mix(mix(field[k+i],field[k+j],a),mix(field[l+i],field[l+j],a),b);
}
void init(){
    int i=0;
    for(string s:{"mount","dai","detail","food","night","lake"}){
        if(!ifstream("build/"+s+".rgb",ios::binary).read((char*)plates[i++],S*S*3))exit(2);
    }
    ifstream f("build/type",ios::binary);
    for(auto&m:typeface){
        f.read((char*)&m.w,4);f.read((char*)&m.h,4);
        m.a.resize(m.w*m.h);f.read((char*)m.a.data(),m.a.size());
    }
    if(!f)exit(3);
    for(int j=0;j<512*512;j++)field[j]=hash1(j);
}
void lettering(int id,int cx,int cy,RGB color,float a,float reveal=1){
    auto &m=typeface[id];int l=cx-m.w/2,t=cy-m.h/2;
    for(int y=0;y<m.h;y++)for(int x=0;x<m.w;x++){
        float p=m.a[y*m.w+x]*(a/255)*sat((reveal*1.3f-float(x)/m.w)*4);
        auto &z=frame[(t+y)*W+l+x];z=mix(z,color,p);
    }
}
void caption(int id,float a){
    if(a<=0)return;
    for(int j=0;j<3;j++)lettering(id,960+j,718+j,ink,a*.68);
    lettering(id,960,717,white,a);
}
void dot(V p,float r,RGB c){
    int x=p.real(),y=p.imag(),d=int(r+1);
    float k=1/(r*r);
    for(int j=max(0,y-d);j<=min(H-1,y+d);j++)
    for(int i=max(0,x-d);i<=min(W-1,x+d);i++){
        float u=sat(1-(sq(i-p.real())+sq(j-p.imag()))*k);
        auto& z=frame[j*W+i];z=z+c*(u*u);
    }
}
void spark(V p,float a){
    dot(p,103,gold*(a*.26f));dot(p,31,gold*(a*.77f));dot(p,8,white*(a*1.73f));
    for(int j=-135;j<136;j+=3)dot(p+V(j,0),3,gold*(a*.64f*sq(1-abs(j)/136.f)));
}
struct Shot{int id;float start,end,width0,width1,x0,x1,y0,y1;};
// Camera positions in the native framing of each plate
Shot shots[]={
 {0,0,8,1248,1100,627,685,315,268},
 {1,8,12,930,1130,710,650,383,246},
 {3,12,16,1210,980,629,692,270,218},
 {2,16,20,1040,1240,710,630,255,288},
 {4,20,23,1120,983,625,711,263,235},
 {6,23,27,1040,1242,643,628,340,320},
 {7,27,31,1220,1060,625,662,278,275},
 {5,31,34,1060,1230,549,619,253,290},
 {8,34,38,1190,945,635,489,286,211},
 {10,38,43,990,1244,701,626,355,295},
 {11,43,48,1244,1156,628,664,325,323},
 {9,48,54,993,1243,627,627,357,273},
 {9,54,64,1243,1246,627,627,273,274}};
RGB tex(const byte_t *p){return {float(*p),float(p[1]),float(p[2])};}
RGB sample(const byte_t* buf,float x,float y){
    x=clamp(x,1.f,1252.f);y=clamp(y,4.f,622.f);
    int i=x,j=y;const auto p=buf+3*(j*S+i);
    return mix(mix(tex(p),tex(p+3),x-i),mix(tex(p+3*S),tex(p+3*S+3),x-i),y-j);
}
struct Camera{
    float x,y,k;
    V screen(V p)const{return (p-V(x,y))*k+V(960,408);}
};
constexpr float PI=M_PI;
// Projected arc in each landscape. Three quadratic control points track an architectural edge or gesture.
V arc(int scene,float u,float t,Camera cam){
    static V pts[][3]={
        {},{{513,630},{950,292},{742,56}},{{73,115},{532,115},{901,304}},
        {{502,291},{881,410},{1126,343}},{{-20,120},{584,338},{911,165}},
        {},{{242,284},{548,356},{879,266}},{{443,294},{725,476},{1034,247}},
        {{0,173},{133,-72},{409,21}},{{615,21},{362,237},{747,377}},
        {},{{-60,503},{627,-427},{1314,503}}};
    if(scene==0)return cam.screen(V(646,330-145*ease((t-1.3f)/6))+polar(34.f,PI*(1+u)));
    if(scene==5)return cam.screen(V(655,345)+V(560*cosf(u*PI),237*sinf(u*PI)));
    if(scene==10)return cam.screen(V(927,379)+V((85+u*122)*cosf(u*PI*1.3f-.3f),(13+u*22)*sinf(u*PI*1.3f-.3f)));
    if(scene==11){float r=304+875*sq(1-ease((t-49.7f)/4.3f));return V(960,86+r)+polar(r,PI*(1+u));}
    if(scene==12)return V(960,390)+polar(304.f,PI*(1+2*u));
    auto &a=pts[scene];return cam.screen(a[0]*sq(1-u)+a[1]*(2*u*(1-u))+a[2]*sq(u));
}
void trail(int scene,float t,float u,Camera cam){
    if(scene==1||scene==6||scene==7||scene==3)return;
    float head=ease((u-.04f)/.78f),tail=ease((u-.31f)/.73f),alpha=1;
    if(scene==0){head=ease(t/2.55f);tail=0;alpha=1-ease((t-3)/2);}
    if(scene==11){head=ease((u-.28f)/.71f);tail=0;}
    if(scene==12){head=.5f+.5f*ease((t-54)/2.7f);tail=0;}
    if(scene!=0&&scene<11)alpha=window(u,.01,1,.2);
    if(alpha<.001)return;
    auto point=[&](float r){return arc(scene,r,t,cam);};
    int steps=scene==0?480:3000;
    V prev=point(tail);
    for(int j=int(tail*steps)+1;j<=head*steps;j++){
        float f=float(j)/steps;V p=point(f);
        float amp=min(2.f,abs(p-prev))*alpha;prev=p;
        if(scene<11&&scene)amp*=sat((f-tail)*6);
        dot(p,10,gold*(amp*.052f));
        dot(p,2.35,RGB{255,209,121}*(amp*(scene==12?.37f:.66f)));
        if(scene==12)dot(p+(p-V(960,390))*(.019f+.004f*sinf(f*19)),1.48,gold*(amp*.24f));
    }
    float glint=alpha*window(head,0,1,.08);
    if(scene==12)glint=ease((t-54)/.55f)*(1-ease((t-56.3f)/1));
    V tip=point(head);spark(tip,glint);
    for(int j=0;j<110;j++){
        float age=fmodf(t*1.23f+hash1(j),1);
        V a=tip+V(-160*age,(hash1(j+100)-.5f)*112*age+44*age*age);
        dot(a,1.6+hash1(j+501)*2.2,gold*(sq(1-age)*glint));
    }
}
// Wind-blown dust moving in depth through the camera frustum
void dust(float t,float amount){
    for(unsigned i=0;i<325;i++){
        float z=1.05f-fmodf(hash1(i+353)+t*.037f,1);
        float x=(hash1(i+143)-.5f)*1.7f+.067f*sinf(t*.64f+i);
        float y=fmodf(hash1(i+728)+t*.029f,1)-.5f;
        V p(960+x*1080/z,408-y*674/z);
        float a=amount*window(z,.07,1.04,.2)*(.43+.29*sinf(i+t*2));
        float r=1.55f/z;
        if(a>.01)dot(p,r,gold*a);
    }
}
// Thin wings rotate around the direction of travel. Far flock crosses the sun.
void flock(float t, float x,float y,float scale){
    for(int i=0;i<9;i++){
        float z=.5+hash1(i+67)*.6;
        V ctr(x+(t*91-abs(i-4)*59)*z,y+26*i*.62+14*sinf(t*1.3+i));
        for(int side:{-1,1})for(float f=0;f<1;f+=.05f){
            float beat=sinf(t*6+i-f*1.13f);
            V p=ctr+V(side*14*f,10*f*beat-2*sinf(PI*f))*z*scale;
            dot(p,(2.5-1.4*f)*z*scale,RGB{-49,-48,-43});
        }
    }
}
// Multi-scale ridges lit by the last light. Different speeds for near and distant terrain.
void mountains(float t,float a){
    if(a<=0)return;
    for(int l=0;l<7;l++)for(int x=0;x<W;x++){
        float u=x+t*(2+l*l*.68f);
        float h=635+l*27-175*sq((x-960)/960.f);
        for(int d=1;d<=128;d*=2)h+=(noise(u*d/236,l*7+18.33f)-.5f)*135/powf(d,.79f);
        for(int y=max(0,(int)h);y<H;y++){
            float b=y-h;
            RGB c=RGB{9,24,34}+RGB{22,29,33}*(1-l/6.f)+RGB{31,35,33}*sat(b/76);
            if(b<2)c=c+gold*((2-b)*.24);
            auto& z=frame[y*W+x];z=mix(z,c,a*sat(b+1));
        }
    }
}
void draw(float t){
    int sc=0;while(sc<12&&t>=shots[sc].end)sc++;
    const auto &s=shots[sc];float u=(t-s.start)/(s.end-s.start);
    float p=.56f*u+.44f*ease(u);
    Camera cam{mix(s.x0,s.x1,p),mix(s.y0,s.y1,p),W/mix(s.width0,s.width1,p)};
    float dawn=ease((t-1.3f)/6),sunY=330-145*dawn;
    float night=ease((t-52)/3.5f);
    float flash=0;
    for(float cut:{8,16,23,34,38,48})flash+=sq(sat(1-fabsf(t-cut)/.38f));
    auto buf=plates[s.id/2]+(s.id%2)*627*S*3;
    #pragma omp parallel for num_threads(3) schedule(static)
    for(int j=0;j<H;j++){
        float y=(j-408)/cam.k+cam.y;
        float bottom=ease((j-470)/300.f);
        for(int i=0;i<W;i++){
            float x=(i-960)/cam.k+cam.x;
            RGB c=sample(buf,x,y);
            if(sc==0){
                float h=310+6*noise(x*.04,16);
                float mask=sat((h-y)*.48f)*sat((c.r-32)*.023f);
                float r2=sq(x-646)+sq(y-sunY);
                float q=1/(1+r2*.000084f);
                c=c*(.48f+.55f*dawn);
                c=c+RGB{140,71,19}*(q*(.4f+dawn))+
                  RGB{255,213,139}*(sat((1156-r2)*.006f)*mask*dawn*1.6f);
                c=c+gold*(sat(1-fabsf(y-301)*.04f)*q*dawn*.31f);
                if(y>340){
                    float m=noise(x*.008f+t*.16f,y*.036f)+.45f*noise(x*.027f+t*.34f,y*.07f);
                    c=c+RGB{46,53,68}*(sat(m-.61f)*sat((c.b-40)*.015f)*sat((y-340)*.02f));
                }
            }
            if(sc==1||sc==3||sc==4){
                float k=(x+y*.55f)/(y+481.f);
                c=c+RGB{56,39,15}*(sq(noise(k*16+t*.23f,1.6f))*(1-i/1920.f));
            }
            if(sc==5&&y<354){
                float m=noise(x*.021f+1.5f*noise(x*.009f,y*.006f+t*.32f),y*.011f+t*.85f);
                c=c+RGB{75,69,57}*(sq(m)*sat((332-y)*.006f));
            }
            if(sc==7||sc==8)c=c*(.99f+.037f*sinf(t*7)+.017f*sinf(t*32));
            if(sc==9||sc==10){
                float water=sc==10?sat((y-377)*.044f):sat((c.b-c.r)*.06f);
                if(water>0){
                    float w=noise(x*.032f+t*.32f,y*.49f+t*1.43f);
                    c=c+RGB{138,112,67}*(water*sq(sat((w-.71f)*3.3f))*(.25f+1/(1+sq((x-230)/65))));
                }
            }
            if(sc>=11){
                if(c.r>160&&y>324)c=c*(1+.32f*sinf(t*3+21*noise(int(y*.41f),int(x*.21f))));
                c=mix(c,RGB{5,14,23}+RGB{18,30,38}*(1/(1+sq((i-960)/541.f)+sq((j-413)/270.f)))+c*.105f,night);
            }
            float vig=1-.22f*sq((i-960)/960.f)-.13f*sq((j-408)/408.f);
            c=c*(vig*(1-bottom*.68f*(1-night)));
            c=c+RGB{2,5,8}+RGB{146,87,34}*(flash*(1.25f-i*.00044f));
            frame[j*W+i]=c;
        }
    }
    mountains(t,night);
    if(sc==0)flock(t,372,119,.89);
    if(sc==10)flock(t-43,588,123,.93);
    if(sc!=9&&sc!=10)dust(t,(sc==12?.86f:sc==0?.27f:.53f));
    trail(sc,t,u,cam);
    if(sc==0){
        float a=window(t,3.45,7.85,.83);
        int y=535+int(19*(1-a));
        for(int j=1;j<5;j++)lettering(12,935+j,y+j,ink,.36f*a);
        lettering(12,935,y,white,a,ease((t-3.42f)/1.65f));
        lettering(13,958,y+112,white,a);
        for(int j=-37;j<=37;j++)for(int i=-20;i<=20;i++){
            auto& z=frame[(y+j)*W+1297+i];
            z=mix(z,RGB{176,47,28},a*(.83f+.17f*hash1(i+j*971)));
        }
        lettering(17,1297,y-17,white,a);lettering(18,1297,y+17,white,a);
    }
    if(sc<12)caption(sc,sc?window(u,.045,.967,.15):window(t,.36,3.69,.7));
    if(sc==12){
        float a=ease((t-54.12f)/1.63f);
        lettering(14,960,364,RGB{255,226,168},a,a);
        lettering(16,960,194,RGB{241,190,117},a);
        lettering(15,960,545,white,ease((t-56)/1.45f));
    }
    float fade=ease(t/1.24f)*ease((64-t)/1.89f);
    #pragma omp parallel for num_threads(3)
    for(int i=0;i<W*H;i++){
        RGB c=frame[i];float grain=(hash1(i+unsigned(t*24)*4237791)-.5f)*5;
        auto channel=[&](float x){return byte_t(clamp((x+grain)*fade,0.f,255.f));};
        out[i*3]=channel(c.r);out[i*3+1]=channel(c.g);out[i*3+2]=channel(c.b);
    }
    fwrite(out,1,sizeof(out),stdout);
}
int main(int argc,char**argv){
    init();
    if(argc>1)for(int i=1;i<argc;i++)draw(atof(argv[i]));
    else for(int i=0;i<FPS*64;i++){
        if(i%120==0)cerr<<"Time "<<i/FPS<<" s\n";
        draw(float(i)/FPS);
    }
}
