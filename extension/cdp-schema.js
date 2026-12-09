// The table of what crosses between the Machine and the person's Chrome: read by extension/control.js and by the Machine's switch
// (machine/browser_control.py reads this same file, between the two schema lines). JSON only between them.
(function (root) {
  'use strict';
  const SCHEMA =
// schema: begin
{
 "about": "What of the Machine's own tabs leaves the person's Chrome (extension/control.js) and what the Machine's switch passes on (machine/browser_control.py), one table for both: only these commands, each with only the params `params` names for it (none for a command it doesn't name), a param that holds an object or a list only in the shape `param_shapes` gives it (other fields dropped; a param without one is a plain value or a list of them; any other kind, or a file in a drag (files), and the command doesn't go); only these events; and of each result and event only these fields. Everything else is dropped. Nothing the page logs or throws on its own crosses as a value: no console call, and an uncaught error only as where it happened (thrown); a value goes only as an answer the Machine asked for (Runtime.evaluate). Taken from what OpenClaw's browser tool sends and reads, recorded against a fenced Chromium. A field's kind: keep (as it is: ids, numbers, names, or the page's own content, like a screenshot or what a script returned), url (an address, absolute or relative, without its keys; one that doesn't read one way only, as scheme://site, //site, /path or a relative path with a plain site and no user or password, is [link]; with only the query values `query_values` names, nothing after a share route `share_routes` names, and no fragment: shownUrl), fragment (never: always empty), text (page content: a title, a dialog's message, an error, as it is, like what a script reads there), headers (only those under `headers`: a body's type and size), attributes (an element's name and value pairs, address values as url; those under `dropped_attributes` never), axproperties (the same for accessibility properties), false (always false: the extra-info events never leave), $name (a shape under defs), [shape] (a list of it). Keys (`keys`): a key event goes only with editor commands `keys.commands` names (any other, as paste, cut or copy, and it doesn't go), and never as a shortcut `keys.clipboard` names (with a modifier it lists: 2 Ctrl, 4 Meta (Cmd), 8 Shift; 0 any); a key event with Ctrl or Meta carries no text. A mouse event never with a button `keys.buttons` names (a middle click pastes the selection on Linux): nothing reaches the person's clipboard or comes from it.",
 "defs": {
  "frame": {
   "id": "keep",
   "parentId": "keep",
   "loaderId": "keep",
   "name": "keep",
   "url": "url",
   "urlFragment": "fragment",
   "securityOrigin": "url",
   "mimeType": "keep"
  },
  "frameTree": {
   "frame": "$frame",
   "childFrames": [
    "$frameTree"
   ]
  },
  "headers": "headers",
  "request": {
   "url": "url",
   "urlFragment": "fragment",
   "method": "keep",
   "headers": "headers",
   "hasPostData": "keep",
   "initialPriority": "keep",
   "referrerPolicy": "keep",
   "isSameSite": "keep"
  },
  "response": {
   "url": "url",
   "status": "keep",
   "statusText": "text",
   "headers": "headers",
   "mimeType": "keep",
   "remoteIPAddress": "keep",
   "remotePort": "keep",
   "fromDiskCache": "keep",
   "fromServiceWorker": "keep",
   "fromPrefetchCache": "keep",
   "encodedDataLength": "keep",
   "timing": "keep",
   "protocol": "keep",
   "securityState": "keep",
   "securityDetails": {
    "protocol": "keep",
    "subjectName": "keep",
    "issuer": "keep",
    "validFrom": "keep",
    "validTo": "keep"
   }
  },
  "remoteObject": {
   "type": "keep",
   "subtype": "keep",
   "className": "keep",
   "value": "keep",
   "unserializableValue": "keep",
   "description": "text",
   "objectId": "keep",
   "preview": "keep"
  },
  "callFrame": {
   "functionName": "keep",
   "scriptId": "keep",
   "url": "url",
   "lineNumber": "keep",
   "columnNumber": "keep"
  },
  "stackTrace": {
   "description": "text",
   "callFrames": [
    "$callFrame"
   ]
  },
  "exceptionDetails": {
   "exceptionId": "keep",
   "text": "text",
   "lineNumber": "keep",
   "columnNumber": "keep",
   "scriptId": "keep",
   "url": "url",
   "stackTrace": "$stackTrace",
   "exception": "$remoteObject",
   "executionContextId": "keep"
  },
  "evaluated": {
   "result": "$remoteObject",
   "exceptionDetails": "$exceptionDetails"
  },
  "axValue": {
   "type": "keep",
   "value": "keep"
  },
  "axNode": {
   "nodeId": "keep",
   "ignored": "keep",
   "role": "$axValue",
   "chromeRole": "$axValue",
   "name": "$axValue",
   "description": "$axValue",
   "value": "$axValue",
   "properties": "axproperties",
   "parentId": "keep",
   "childIds": "keep",
   "backendDOMNodeId": "keep",
   "frameId": "keep"
  },
  "node": {
   "nodeId": "keep",
   "parentId": "keep",
   "backendNodeId": "keep",
   "nodeType": "keep",
   "nodeName": "keep",
   "localName": "keep",
   "nodeValue": "keep",
   "childNodeCount": "keep",
   "attributes": "attributes",
   "documentURL": "url",
   "baseURL": "url",
   "frameId": "keep",
   "contentDocument": "$node",
   "shadowRootType": "keep",
   "pseudoType": "keep",
   "isSVG": "keep"
  },
  "fetchPaused": {
   "requestId": "keep",
   "request": "$request",
   "frameId": "keep",
   "resourceType": "keep",
   "responseErrorReason": "keep",
   "responseStatusCode": "keep",
   "responseStatusText": "keep",
   "responseHeaders": "headers",
   "networkId": "keep",
   "redirectedRequestId": "keep"
  },
  "thrown": {
   "exceptionId": "keep",
   "text": "text",
   "lineNumber": "keep",
   "columnNumber": "keep",
   "scriptId": "keep",
   "url": "url",
   "stackTrace": "$stackTrace",
   "executionContextId": "keep"
  }
 },
 "commands": {
  "Accessibility.disable": {},
  "Accessibility.enable": {},
  "Accessibility.getFullAXTree": {
   "nodes": [
    "$axNode"
   ]
  },
  "Accessibility.queryAXTree": {
   "nodes": [
    "$axNode"
   ]
  },
  "DOM.describeNode": {
   "node": "$node"
  },
  "DOM.disable": {},
  "DOM.discardSearchResults": {},
  "DOM.enable": {},
  "DOM.getBoxModel": {
   "model": "keep"
  },
  "DOM.getContentQuads": {
   "quads": "keep"
  },
  "DOM.getDocument": {
   "root": "$node"
  },
  "DOM.getSearchResults": {
   "nodeIds": "keep"
  },
  "DOM.performSearch": {
   "searchId": "keep",
   "resultCount": "keep"
  },
  "DOM.pushNodesByBackendIdsToFrontend": {
   "nodeIds": "keep"
  },
  "DOM.resolveNode": {
   "object": "$remoteObject"
  },
  "DOM.scrollIntoViewIfNeeded": {},
  "DOM.setAttributeValue": {},
  "Emulation.clearDeviceMetricsOverride": {},
  "Emulation.setDeviceMetricsOverride": {},
  "Emulation.setEmulatedMedia": {},
  "Emulation.setFocusEmulationEnabled": {},
  "Emulation.setLocaleOverride": {},
  "Emulation.setTimezoneOverride": {},
  "Emulation.setTouchEmulationEnabled": {},
  "Fetch.continueRequest": {},
  "Fetch.continueWithAuth": {},
  "Fetch.disable": {},
  "Fetch.enable": {},
  "Fetch.failRequest": {},
  "IO.close": {},
  "IO.read": {
   "data": "keep",
   "base64Encoded": "keep",
   "eof": "keep"
  },
  "Input.dispatchDragEvent": {},
  "Input.dispatchKeyEvent": {},
  "Input.dispatchMouseEvent": {},
  "Input.insertText": {},
  "Input.setInterceptDrags": {},
  "Inspector.enable": {},
  "Log.disable": {},
  "Log.enable": {},
  "Network.disable": {},
  "Network.enable": {},
  "Network.getResponseBody": {
   "body": "keep",
   "base64Encoded": "keep"
  },
  "Page.addScriptToEvaluateOnNewDocument": {
   "identifier": "keep"
  },
  "Page.bringToFront": {},
  "Page.captureScreenshot": {
   "data": "keep"
  },
  "Page.createIsolatedWorld": {
   "executionContextId": "keep"
  },
  "Page.disable": {},
  "Page.enable": {},
  "Page.getFrameTree": {
   "frameTree": "$frameTree"
  },
  "Page.getLayoutMetrics": {
   "layoutViewport": "keep",
   "visualViewport": "keep",
   "contentSize": "keep",
   "cssLayoutViewport": "keep",
   "cssVisualViewport": "keep",
   "cssContentSize": "keep"
  },
  "Page.getNavigationHistory": {
   "currentIndex": "keep",
   "entries": [
    {
     "id": "keep",
     "url": "url",
     "userTypedURL": "url",
     "title": "text",
     "transitionType": "keep"
    }
   ]
  },
  "Page.handleJavaScriptDialog": {},
  "Page.navigate": {
   "frameId": "keep",
   "loaderId": "keep",
   "errorText": "text",
   "isDownload": "keep"
  },
  "Page.navigateToHistoryEntry": {},
  "Page.printToPDF": {
   "data": "keep",
   "stream": "keep"
  },
  "Page.reload": {},
  "Page.screencastFrameAck": {},
  "Page.setFontFamilies": {},
  "Page.setLifecycleEventsEnabled": {},
  "Page.startScreencast": {},
  "Page.stopLoading": {},
  "Page.stopScreencast": {},
  "Runtime.addBinding": {},
  "Runtime.callFunctionOn": "$evaluated",
  "Runtime.disable": {},
  "Runtime.enable": {},
  "Runtime.evaluate": "$evaluated",
  "Runtime.getProperties": {
   "result": [
    {
     "name": "keep",
     "value": "$remoteObject",
     "enumerable": "keep",
     "configurable": "keep",
     "writable": "keep",
     "isOwn": "keep"
    }
   ],
   "exceptionDetails": "$exceptionDetails"
  },
  "Runtime.releaseObject": {},
  "Runtime.removeBinding": {},
  "Runtime.runIfWaitingForDebugger": {},
  "Runtime.terminateExecution": {}
 },
 "events": {
  "Fetch.authRequired": {
   "requestId": "keep",
   "request": "$request",
   "frameId": "keep",
   "resourceType": "keep",
   "authChallenge": {
    "source": "keep",
    "origin": "url",
    "scheme": "keep",
    "realm": "keep"
   }
  },
  "Fetch.requestPaused": "$fetchPaused",
  "Inspector.targetCrashed": {},
  "Log.entryAdded": {
   "entry": {
    "source": "keep",
    "level": "keep",
    "url": "url"
   }
  },
  "Network.loadingFailed": {
   "requestId": "keep",
   "timestamp": "keep",
   "type": "keep",
   "errorText": "text",
   "canceled": "keep",
   "blockedReason": "keep",
   "corsErrorStatus": {
    "corsError": "keep"
   }
  },
  "Network.loadingFinished": {
   "requestId": "keep",
   "timestamp": "keep",
   "encodedDataLength": "keep"
  },
  "Network.requestServedFromCache": {
   "requestId": "keep"
  },
  "Network.requestWillBeSent": {
   "requestId": "keep",
   "loaderId": "keep",
   "documentURL": "url",
   "request": "$request",
   "timestamp": "keep",
   "wallTime": "keep",
   "redirectHasExtraInfo": false,
   "redirectResponse": "$response",
   "type": "keep",
   "frameId": "keep",
   "hasUserGesture": "keep"
  },
  "Network.responseReceived": {
   "requestId": "keep",
   "loaderId": "keep",
   "timestamp": "keep",
   "type": "keep",
   "response": "$response",
   "hasExtraInfo": false,
   "frameId": "keep"
  },
  "Page.domContentEventFired": {
   "timestamp": "keep"
  },
  "Page.frameAttached": {
   "frameId": "keep",
   "parentFrameId": "keep"
  },
  "Page.frameDetached": {
   "frameId": "keep",
   "reason": "keep"
  },
  "Page.frameNavigated": {
   "frame": "$frame",
   "type": "keep"
  },
  "Page.frameRequestedNavigation": {
   "frameId": "keep",
   "reason": "keep",
   "url": "url",
   "disposition": "keep"
  },
  "Page.javascriptDialogClosed": {
   "result": "keep"
  },
  "Page.javascriptDialogOpening": {
   "url": "url",
   "message": "text",
   "type": "keep",
   "hasBrowserHandler": "keep",
   "defaultPrompt": "text"
  },
  "Page.lifecycleEvent": {
   "frameId": "keep",
   "loaderId": "keep",
   "name": "keep",
   "timestamp": "keep"
  },
  "Page.loadEventFired": {
   "timestamp": "keep"
  },
  "Page.navigatedWithinDocument": {
   "frameId": "keep",
   "url": "url",
   "navigationType": "keep"
  },
  "Page.screencastFrame": {
   "data": "keep",
   "metadata": "keep",
   "sessionId": "keep"
  },
  "Runtime.bindingCalled": {
   "name": "keep",
   "payload": "keep",
   "executionContextId": "keep"
  },
  "Runtime.exceptionThrown": {
   "timestamp": "keep",
   "exceptionDetails": "$thrown"
  },
  "Runtime.executionContextCreated": {
   "context": {
    "id": "keep",
    "origin": "url",
    "name": "keep",
    "uniqueId": "keep",
    "auxData": {
     "frameId": "keep",
     "isDefault": "keep",
     "type": "keep"
    }
   }
  },
  "Runtime.executionContextDestroyed": {
   "executionContextId": "keep",
   "executionContextUniqueId": "keep"
  },
  "Runtime.executionContextsCleared": {}
 },
 "tab": {
  "targetId": "keep",
  "url": "url",
  "title": "keep"
 },
 "url_attributes": [
  "href",
  "src",
  "action",
  "formaction",
  "ping",
  "poster",
  "cite",
  "data",
  "background",
  "longdesc",
  "manifest",
  "xlink:href"
 ],
 "dropped_attributes": [
  "srcset",
  "imagesrcset"
 ],
 "params": {
  "Accessibility.disable": [],
  "Accessibility.enable": [],
  "Accessibility.getFullAXTree": [
   "frameId",
   "depth"
  ],
  "Accessibility.queryAXTree": [
   "backendNodeId",
   "nodeId",
   "objectId",
   "accessibleName",
   "role"
  ],
  "DOM.describeNode": [
   "nodeId",
   "backendNodeId",
   "objectId",
   "depth",
   "pierce"
  ],
  "DOM.disable": [],
  "DOM.discardSearchResults": [
   "searchId"
  ],
  "DOM.enable": [],
  "DOM.getBoxModel": [
   "nodeId",
   "backendNodeId",
   "objectId"
  ],
  "DOM.getContentQuads": [
   "nodeId",
   "backendNodeId",
   "objectId"
  ],
  "DOM.getDocument": [
   "depth",
   "pierce"
  ],
  "DOM.getSearchResults": [
   "searchId",
   "fromIndex",
   "toIndex"
  ],
  "DOM.performSearch": [
   "query",
   "includeUserAgentShadowDOM"
  ],
  "DOM.pushNodesByBackendIdsToFrontend": [
   "backendNodeIds"
  ],
  "DOM.resolveNode": [
   "nodeId",
   "backendNodeId",
   "executionContextId",
   "objectGroup"
  ],
  "DOM.scrollIntoViewIfNeeded": [
   "nodeId",
   "backendNodeId",
   "objectId",
   "rect"
  ],
  "DOM.setAttributeValue": [
   "nodeId",
   "name",
   "value"
  ],
  "Emulation.clearDeviceMetricsOverride": [],
  "Emulation.setDeviceMetricsOverride": [
   "width",
   "height",
   "deviceScaleFactor",
   "mobile",
   "screenWidth",
   "screenHeight",
   "screenOrientation",
   "dontSetVisibleSize"
  ],
  "Emulation.setEmulatedMedia": [
   "media",
   "features"
  ],
  "Emulation.setFocusEmulationEnabled": [
   "enabled"
  ],
  "Emulation.setLocaleOverride": [
   "locale"
  ],
  "Emulation.setTimezoneOverride": [
   "timezoneId"
  ],
  "Emulation.setTouchEmulationEnabled": [
   "enabled",
   "maxTouchPoints"
  ],
  "Fetch.continueRequest": [
   "requestId"
  ],
  "Fetch.continueWithAuth": [
   "requestId",
   "authChallengeResponse"
  ],
  "Fetch.disable": [],
  "Fetch.enable": [
   "patterns",
   "handleAuthRequests"
  ],
  "Fetch.failRequest": [
   "requestId",
   "errorReason"
  ],
  "IO.close": [
   "handle"
  ],
  "IO.read": [
   "handle",
   "offset",
   "size"
  ],
  "Input.dispatchDragEvent": [
   "type",
   "x",
   "y",
   "data",
   "modifiers"
  ],
  "Input.dispatchKeyEvent": [
   "type",
   "modifiers",
   "text",
   "unmodifiedText",
   "code",
   "key",
   "windowsVirtualKeyCode",
   "autoRepeat",
   "isKeypad",
   "location",
   "commands"
  ],
  "Input.dispatchMouseEvent": [
   "type",
   "x",
   "y",
   "modifiers",
   "button",
   "buttons",
   "clickCount",
   "force",
   "deltaX",
   "deltaY",
   "pointerType"
  ],
  "Input.insertText": [
   "text"
  ],
  "Input.setInterceptDrags": [
   "enabled"
  ],
  "Inspector.enable": [],
  "Log.disable": [],
  "Log.enable": [],
  "Network.disable": [],
  "Network.enable": [],
  "Network.getResponseBody": [
   "requestId"
  ],
  "Page.addScriptToEvaluateOnNewDocument": [
   "source",
   "worldName",
   "runImmediately"
  ],
  "Page.bringToFront": [],
  "Page.captureScreenshot": [
   "format",
   "quality",
   "clip",
   "captureBeyondViewport",
   "fromSurface",
   "optimizeForSpeed"
  ],
  "Page.createIsolatedWorld": [
   "frameId",
   "worldName"
  ],
  "Page.disable": [],
  "Page.enable": [],
  "Page.getFrameTree": [],
  "Page.getLayoutMetrics": [],
  "Page.getNavigationHistory": [],
  "Page.handleJavaScriptDialog": [
   "accept",
   "promptText"
  ],
  "Page.navigate": [
   "url",
   "frameId",
   "transitionType"
  ],
  "Page.navigateToHistoryEntry": [
   "entryId"
  ],
  "Page.printToPDF": [
   "landscape",
   "displayHeaderFooter",
   "printBackground",
   "scale",
   "paperWidth",
   "paperHeight",
   "marginTop",
   "marginBottom",
   "marginLeft",
   "marginRight",
   "pageRanges",
   "headerTemplate",
   "footerTemplate",
   "preferCSSPageSize",
   "transferMode",
   "generateTaggedPDF",
   "generateDocumentOutline"
  ],
  "Page.reload": [
   "ignoreCache"
  ],
  "Page.screencastFrameAck": [
   "sessionId"
  ],
  "Page.setFontFamilies": [
   "fontFamilies",
   "forScripts"
  ],
  "Page.setLifecycleEventsEnabled": [
   "enabled"
  ],
  "Page.startScreencast": [
   "format",
   "quality",
   "maxWidth",
   "maxHeight",
   "everyNthFrame"
  ],
  "Page.stopLoading": [],
  "Page.stopScreencast": [],
  "Runtime.addBinding": [
   "name",
   "executionContextName"
  ],
  "Runtime.callFunctionOn": [
   "functionDeclaration",
   "objectId",
   "arguments",
   "returnByValue",
   "awaitPromise",
   "userGesture",
   "executionContextId"
  ],
  "Runtime.disable": [],
  "Runtime.enable": [],
  "Runtime.evaluate": [
   "expression",
   "contextId",
   "returnByValue",
   "awaitPromise",
   "userGesture"
  ],
  "Runtime.getProperties": [
   "objectId",
   "ownProperties"
  ],
  "Runtime.releaseObject": [
   "objectId"
  ],
  "Runtime.removeBinding": [
   "name"
  ],
  "Runtime.runIfWaitingForDebugger": [],
  "Runtime.terminateExecution": []
 },
 "param_shapes": {
  "DOM.scrollIntoViewIfNeeded": {
   "rect": {
    "x": "keep",
    "y": "keep",
    "width": "keep",
    "height": "keep"
   }
  },
  "Emulation.setDeviceMetricsOverride": {
   "screenOrientation": {
    "type": "keep",
    "angle": "keep"
   }
  },
  "Emulation.setEmulatedMedia": {
   "features": [
    {
     "name": "keep",
     "value": "keep"
    }
   ]
  },
  "Fetch.continueWithAuth": {
   "authChallengeResponse": {
    "response": "keep",
    "username": "keep",
    "password": "keep"
   }
  },
  "Fetch.enable": {
   "patterns": [
    {
     "urlPattern": "keep",
     "resourceType": "keep",
     "requestStage": "keep"
    }
   ]
  },
  "Input.dispatchDragEvent": {
   "data": {
    "items": [
     {
      "mimeType": "keep",
      "data": "keep",
      "title": "keep",
      "baseURL": "keep"
     }
    ],
    "dragOperationsMask": "keep",
    "files": "refuse"
   }
  },
  "Page.captureScreenshot": {
   "clip": {
    "x": "keep",
    "y": "keep",
    "width": "keep",
    "height": "keep",
    "scale": "keep"
   }
  },
  "Page.setFontFamilies": {
   "fontFamilies": {
    "standard": "keep",
    "fixed": "keep",
    "serif": "keep",
    "sansSerif": "keep",
    "cursive": "keep",
    "fantasy": "keep",
    "math": "keep"
   },
   "forScripts": [
    {
     "script": "keep",
     "fontFamilies": {
      "standard": "keep",
      "fixed": "keep",
      "serif": "keep",
      "sansSerif": "keep",
      "cursive": "keep",
      "fantasy": "keep",
      "math": "keep"
     }
    }
   ]
  },
  "Runtime.callFunctionOn": {
   "arguments": [
    {
     "value": "any",
     "unserializableValue": "keep",
     "objectId": "keep"
    }
   ]
  }
 },
 "headers": [
  "content-type",
  "content-length",
  "content-encoding"
 ],
 "query_values": [
  "q",
  "page",
  "hl",
  "lang",
  "sort",
  "tab"
 ],
 "share_routes": [
  "s",
  "share",
  "d",
  "invite"
 ],
 "keys": {
  "commands": [
   "canceloperation",
   "deletebackward",
   "deleteforward",
   "deletetobeginningofline",
   "deletetoendofline",
   "deletewordbackward",
   "deletewordforward",
   "insertbacktab",
   "insertlinebreak",
   "insertnewline",
   "insertparagraphseparator",
   "inserttab",
   "movebackward",
   "movedown",
   "movedownandmodifyselection",
   "moveforward",
   "moveleft",
   "moveleftandmodifyselection",
   "movepagedown",
   "movepagedownandmodifyselection",
   "movepageup",
   "movepageupandmodifyselection",
   "moveright",
   "moverightandmodifyselection",
   "movetobeginningofdocument",
   "movetobeginningofdocumentandmodifyselection",
   "movetobeginningofline",
   "movetobeginningoflineandmodifyselection",
   "movetobeginningofparagraph",
   "movetoendofdocument",
   "movetoendofdocumentandmodifyselection",
   "movetoendofline",
   "movetoendoflineandmodifyselection",
   "movetoendofparagraph",
   "moveup",
   "moveupandmodifyselection",
   "movewordleft",
   "movewordleftandmodifyselection",
   "movewordright",
   "movewordrightandmodifyselection",
   "redo",
   "scrollpagedown",
   "scrollpageup",
   "scrolltobeginningofdocument",
   "scrolltoendofdocument",
   "selectall",
   "undo"
  ],
  "clipboard": [
   {
    "modifiers": 6,
    "keys": [
     "c",
     "v",
     "x",
     "insert"
    ],
    "codes": [
     "KeyC",
     "KeyV",
     "KeyX",
     "Insert"
    ],
    "virtual": [
     45,
     67,
     86,
     88
    ]
   },
   {
    "modifiers": 8,
    "keys": [
     "delete",
     "insert"
    ],
    "codes": [
     "Delete",
     "Insert"
    ],
    "virtual": [
     45,
     46
    ]
   },
   {
    "modifiers": 0,
    "keys": [
     "copy",
     "cut",
     "paste"
    ],
    "codes": [
     "Copy",
     "Cut",
     "Paste"
    ],
    "virtual": []
   }
  ],
  "buttons": [
   "middle"
  ]
 }
}
// schema: end
  ;
  if (typeof module === 'object' && module.exports) module.exports = SCHEMA;
  else root.CdpSchema = SCHEMA;
})(typeof self !== 'undefined' ? self : this);
