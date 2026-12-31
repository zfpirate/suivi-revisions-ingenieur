package be.capuliege.carnet;
import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebChromeClient;
import android.webkit.ValueCallback;
import android.widget.*;
import org.json.JSONObject;
import org.json.JSONTokener;
import java.io.*;
import java.nio.charset.StandardCharsets;

public class MainActivity extends Activity {
    WebView web;
    String pending;
    ValueCallback<Uri[]> fileCallback;
    @Override public void onCreate(Bundle b) {
        super.onCreate(b);
        LinearLayout layout=new LinearLayout(this);
        layout.setOrientation(LinearLayout.VERTICAL);
        LinearLayout tools=new LinearLayout(this);
        Button export=new Button(this), imp=new Button(this);
        int blue=android.graphics.Color.parseColor("#245cce");
        export.setTextColor(blue); imp.setTextColor(blue);
        tools.setBackgroundColor(android.graphics.Color.parseColor("#e6efff"));
        export.setText("Exporter"); imp.setText("Importer");
        tools.addView(export,new LinearLayout.LayoutParams(0,-2,1));
        tools.addView(imp,new LinearLayout.LayoutParams(0,-2,1));
        Button update=new Button(this);
        update.setTextColor(blue);
        update.setText("Mises à jour");
        tools.addView(update,new LinearLayout.LayoutParams(0,-2,1));
        update.setOnClickListener(v -> startActivity(new Intent(Intent.ACTION_VIEW,
            Uri.parse("https://github.com/zfpirate/suivi-revisions-ingenieur/releases/latest"))));
        layout.addView(tools);
        web=new WebView(this);
        web.getSettings().setJavaScriptEnabled(true);
        web.getSettings().setDomStorageEnabled(true);
        web.setWebViewClient(new WebViewClient());
        web.setWebChromeClient(new WebChromeClient() {
            @Override public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback,
                    FileChooserParams params) {
                if(fileCallback!=null)fileCallback.onReceiveValue(null);
                fileCallback=callback;
                try { startActivityForResult(params.createIntent(),3); }
                catch(Exception e){fileCallback=null;callback.onReceiveValue(null);}
                return true;
            }
        });
        layout.addView(web,new LinearLayout.LayoutParams(-1,0,1));
        setContentView(layout);
        web.loadUrl("file:///android_asset/index.html");
        export.setOnClickListener(v -> web.evaluateJavascript("snapshot()",result -> {
            try {
                pending=(String)new JSONTokener(result).nextValue();
                Intent i=new Intent(Intent.ACTION_CREATE_DOCUMENT);
                i.setType("application/json");i.addCategory(Intent.CATEGORY_OPENABLE);
                i.putExtra(Intent.EXTRA_TITLE,"cap-uliege-carnet.json");startActivityForResult(i,1);
            } catch(Exception e){toast("Export impossible");}
        }));
        imp.setOnClickListener(v -> {
            Intent i=new Intent(Intent.ACTION_OPEN_DOCUMENT);
            i.setType("*/*");i.addCategory(Intent.CATEGORY_OPENABLE);startActivityForResult(i,2);
        });
    }
    void toast(String s){Toast.makeText(this,s,Toast.LENGTH_LONG).show();}
    @Override protected void onActivityResult(int req,int res,Intent i){
        super.onActivityResult(req,res,i);
        if(req==3){
            if(fileCallback!=null){fileCallback.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(res,i));fileCallback=null;}
            return;
        }
        if(res!=RESULT_OK||i==null||i.getData()==null)return;
        Uri u=i.getData();
        try {
            if(req==1){
                try(OutputStream out=getContentResolver().openOutputStream(u)){
                    out.write(pending.getBytes(StandardCharsets.UTF_8));
                }
                toast("Carnet exporté");
            } else if(req==2){
                String raw;
                try(BufferedReader r=new BufferedReader(new InputStreamReader(getContentResolver().openInputStream(u),StandardCharsets.UTF_8))){
                    StringBuilder sb=new StringBuilder();String line;
                    while((line=r.readLine())!=null)sb.append(line).append('\n');
                    raw=sb.toString();
                }
                final String data=raw;
                new AlertDialog.Builder(this).setMessage("Remplacer le carnet actuel ?")
                  .setNegativeButton("Annuler",null).setPositiveButton("Importer",(d,w) ->
                    web.evaluateJavascript("restore("+JSONObject.quote(data)+")",r -> toast("true".equals(r)?"Carnet importé":"Fichier invalide")))
                  .show();
            }
        }catch(Exception e){toast("Impossible de lire ou écrire le fichier");}
    }
}
