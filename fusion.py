for chunk in search_chunks:
                            if chunk.web:
                                st.markdown(f'<div class="source-box">📌 <a href="{chunk.web.uri}" target="_blank" style="color:#60a5fa; font-weight:bold; text-decoration:none;">{chunk.web.title}</a></div>', unsafe_allow_html=True)
                except:
                    pass
                
                # النطق الصوتي التلقائي باللهجة النجدية على الأيفون
                audio_script = f"""
                <script>
                var msg = new SpeechSynthesisUtterance({repr(response.text)});
                msg.lang = 'ar-SA';
                window.speechSynthesis.speak(msg);
                </script>
                """
                st.components.v1.html(audio_script, height=0)
                
        except Exception as e:
            st.error(f"حصل خلاف بسيط: {e}")