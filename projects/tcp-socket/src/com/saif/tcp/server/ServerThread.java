package com.saif.tcp.server;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

/**
 * Owns the socket for one accepted connection and handles its line-based echo requests.
 * Pass the connected socket to {@link #ServerThread(Socket)}, then call the inherited
 * {@link #start()} method to serve it on a separate thread. See {@link #run()} for how
 * the worker echoes lines, handles {@code exit}, and responds to a disconnect.
 */
public class ServerThread extends Thread {
    private Socket socket;

    /**
     * Creates a worker that takes ownership of the connected socket.
     *
     * @param socket the socket returned by the listener when it accepted the client
     */
    public ServerThread(Socket socket) {
        this.socket = socket;
    }

    /**
     * Echoes lines until a client line lowercased using the default locale matches
     * {@code exit}. The exit line gets no reply. An I/O exception during stream setup
     * or reading also ends the worker. On termination, the worker attempts to close
     * the socket.
     *
     * <p>At end of input, {@code readLine()} returns {@code null} and the loop keeps
     * trying to send the literal line {@code null}. The writer suppresses write errors,
     * so a client disconnect can leave the worker spinning.
     */
    @Override
    public void run() {
        try {
            System.out.println("Client Connected");

            BufferedReader input = new BufferedReader(new InputStreamReader(socket.getInputStream()));
            PrintWriter output = new PrintWriter(socket.getOutputStream(), true);

            while (true) {
                String clientLine = input.readLine();
                if (clientLine != null && clientLine.toLowerCase().equals("exit")) {
                    break;
                }
                output.println(clientLine);
            }
        } catch (IOException e) {
            System.out.println("Oops: " + e.getMessage());
        } finally {
            try {
                socket.close();
            } catch (IOException e) {

            }
        }

    }
}
